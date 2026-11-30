"""The original at the resolution a part limit can afford, and how well a design matches it there.

    voxels(file)             a model as a fine occupancy + colour grid (2 LDU), hollows of bricks filled
    scale_for(vox, n, N)     the shrink factor s at which the model, redrawn on the LEGO grid, needs about N parts
    target(vox, s)           the model shrunk by s and redrawn on the LEGO grid (1 stud x 1 plate x 1 stud cells):
                             a cell is filled when at least half of it is; its colour is the most common surface colour
    score(design, T)         the design redrawn on the same grid (best of four quarter turns, own size normalised),
                             compared with the target cell by cell

Units: LDraw (LDU). x, z horizontal, -y up. One stud = 20 LDU, one plate = 8 LDU.
Geometry comes from BrickNet's convex collision shapes (one .cvx.obj per part, in the LDraw part frame).
Everything here is plain computation; no model is called.
"""

import collections
import functools
import json
import math
import os
from pathlib import Path

import numpy as np

P = 2.0                       # fine sampling pitch, LDU
WALL = 1.3                    # LDU by which every convex piece is thickened when it is sampled
CELL = np.array([20.0, 8.0, 20.0])
HERE = Path(__file__).resolve().parent


def read_parts(path) -> list:
    """(stem, colour code, 3x3 rotation, position) of every part line of a flat LDraw file."""
    out = []
    for ln in open(path, errors="replace"):
        t = ln.split()
        if len(t) >= 15 and t[0] == "1":
            v = [float(x) for x in t[2:14]]
            name = " ".join(t[14:]).lower().replace("\\", "/").split("/")[-1]
            out.append((name[:-4] if name.endswith(".dat") else name, int(t[1]), np.array(v[3:]).reshape(3, 3), np.array(v[:3])))
    return out


@functools.lru_cache(maxsize=None)
def _hulls(stem: str):
    """The part as convex pieces in its own frame: a list of (A, b) with A x + b <= 0 inside."""
    from bricknet.collision import data_dir
    from scipy.spatial import ConvexHull, QhullError

    from brickagent import catalog

    names = [stem]
    try:
        names.append(catalog.resolve(stem))
    except Exception:  # noqa: BLE001
        pass
    f = next((data_dir() / "cvx" / f"{n}.cvx.obj" for n in names if (data_dir() / "cvx" / f"{n}.cvx.obj").exists()), None)
    groups = []
    if f is not None:
        cur = []
        for ln in open(f):
            if ln.startswith("o "):
                cur = []
                groups.append(cur)
            elif ln.startswith("v "):
                if not groups:
                    groups.append(cur)
                cur.append([float(x) for x in ln.split()[1:4]])
    else:  # no collision shape: the part's bounding box
        lo, hi = catalog.measure(names[-1])
        groups = [[[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]]
    out = []
    for g in groups:
        v = np.array(g)
        if len(v) < 4:
            continue
        try:
            eq = ConvexHull(v).equations
        except QhullError:
            continue
        out.append((eq[:, :3].copy(), eq[:, 3].copy(), v.min(0), v.max(0)))
    return out


def voxels(path) -> dict:
    parts = read_parts(path)
    lo = np.full(3, np.inf)
    hi = np.full(3, -np.inf)
    placed = []
    for index, (stem, colour, R, t) in enumerate(parts):
        for A, b, vlo, vhi in _hulls(stem):
            corners = np.array([[x, y, z] for x in (vlo[0], vhi[0]) for y in (vlo[1], vhi[1]) for z in (vlo[2], vhi[2])]) @ R.T + t
            Ri = np.linalg.inv(R)
            Aw = A @ Ri
            placed.append((Aw, b - Aw @ t, corners.min(0), corners.max(0), colour, index))
            lo, hi = np.minimum(lo, corners.min(0)), np.maximum(hi, corners.max(0))
    lo = np.floor(lo / P) * P
    shape = np.maximum(1, np.ceil((hi - lo) / P).astype(int))
    occ = np.zeros(shape, bool)
    col = np.full(shape, -1, np.int32)
    pid = np.full(shape, -1, np.int32)
    for Aw, bw, plo, phi, colour, index in placed:
        i0 = np.maximum(0, np.floor((plo - WALL - lo) / P).astype(int))
        i1 = np.minimum(shape, np.ceil((phi + WALL - lo) / P).astype(int))
        if (i1 <= i0).any():
            continue
        ax = [lo[k] + (np.arange(i0[k], i1[k]) + 0.5) * P for k in range(3)]
        pts = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3)
        # within WALL of the piece: BrickNet's collision shapes are slightly shrunk and a brick's wall is thinner than a
        # voxel, so a strict test leaves bricks as frames with holes one can see through
        inside = ((pts @ Aw.T + bw) <= WALL).all(1).reshape([len(a) for a in ax])
        sl = tuple(slice(i0[k], i1[k]) for k in range(3))
        occ[sl] |= inside
        col[sl][inside] = colour
        pid[sl][inside] = index
    solid = occ.copy()
    for k in (0, 2):  # closed in by material on both sides along x and along z ...
        fwd = np.maximum.accumulate(occ, axis=k)
        back = np.flip(np.maximum.accumulate(np.flip(occ, k), axis=k), k)
        solid = (fwd & back) if k == 0 else (solid & fwd & back)
    above = np.maximum.accumulate(occ, axis=1)  # ... and by material above (-y is up; the ground closes it below)
    solid = occ | (solid & above)
    return {"occ": solid, "shell": occ, "col": col, "pid": pid, "lo": lo, "n": len(parts)}


def _dominant(codes) -> int:
    codes = codes[codes >= 0]
    return int(collections.Counter(codes.tolist()).most_common(1)[0][0]) if len(codes) else -1


def redraw(vox: dict, s: float, R: int = 0, dims=None, colours: bool = True) -> tuple:
    """The model on the LEGO grid after shrinking by s (and R quarter turns about the vertical).
    Returns (filled, colour) arrays indexed [x, layer from the ground up, z]. With `dims` the model is drawn on a
    grid of that size, centred in x and z."""
    occ, col = vox["occ"], vox["col"]
    if R:
        occ, col = np.rot90(occ, R, axes=(0, 2)), np.rot90(col, R, axes=(0, 2))
    occ, col = occ[:, ::-1, :], col[:, ::-1, :]  # layers from the ground up
    cell = CELL * s
    ext = np.array(occ.shape) * P
    n = np.maximum(1, np.ceil(ext / cell - 1e-6).astype(int)) if dims is None else np.array(dims)
    off = np.array([(n[0] * cell[0] - ext[0]) / 2, 0.0, (n[2] * cell[2] - ext[2]) / 2])  # centred in x and z, on the ground
    idx = [np.clip(((np.arange(occ.shape[k]) + 0.5) * P + off[k]) / cell[k], 0, n[k] - 1).astype(int) for k in range(3)]
    count = np.zeros(n)
    I, J, K = np.meshgrid(*idx, indexing="ij")
    np.add.at(count, (I, J, K), occ)
    frac = np.minimum(1.0, count / np.prod(cell / P))
    filled = frac  # how much of each cell is filled, 0..1 (nothing is rounded away: thin walls stay as part-filled cells)
    colour = np.full(n, -1, np.int32)
    if not colours:
        return filled, colour
    surf = vox["shell"]
    if R:
        surf = np.rot90(surf, R, axes=(0, 2))
    surf = surf[:, ::-1, :]
    flatc = np.where(surf, col, -1)
    order = np.ravel_multi_index((I, J, K), n).ravel()
    codes = flatc.ravel()
    keep = codes >= 0
    if keep.any():
        uniq, inv = np.unique(codes[keep], return_inverse=True)
        key, cnt = np.unique(order[keep].astype(np.int64) * len(uniq) + inv, return_counts=True)
        cell_id, ci = key // len(uniq), key % len(uniq)
        last = np.lexsort((cnt, cell_id))            # within a cell, the most common colour comes last
        ends = np.r_[np.flatnonzero(np.diff(cell_id[last])), len(last) - 1]
        colour.flat[cell_id[last][ends]] = uniq[ci[last][ends]]
    for _ in range(6):  # a cell deep inside has no surface of its own: it takes the colour of a neighbour
        todo = (frac >= 0.02) & (colour < 0)
        if not todo.any():
            break
        for axis in (1, 0, 2):
            for step in (1, -1):
                near = np.roll(colour, step, axis)
                edge = [slice(None)] * 3
                edge[axis] = 0 if step == 1 else -1
                near[tuple(edge)] = -1
                take = todo & (colour < 0) & (near >= 0)
                colour[take] = near[take]
    colour[frac < 0.02] = -1
    return filled, colour


def scale_for(n: int, limit: int) -> float:
    """The shrink factor at which the model keeps its average volume per part with `limit` parts instead of n:
    volume falls with the cube of the factor, so s = (n / limit) ** (1/3)."""
    return round((n / limit) ** (1 / 3), 3)


def target(vox: dict, s: float) -> dict:
    filled, colour = redraw(vox, s)
    return {"s": s, "filled": filled, "colour": colour, "size": (np.array(vox["occ"].shape) * P).tolist()}


SIZES = (0.7, 0.8, 0.9, 1.0, 1.12, 1.25, 1.4)


def score(design: dict, T: dict) -> dict:
    """Agreement of a design with the target on the target's grid, 0..1: sum over cells of min(fill) / sum of max(fill);
    `both` counts a cell only where the colours agree too. The design's own size, quarter turn and position do not
    matter: the best of four turns, seven sizes around "same bounding box" and all shifts on the ground counts."""
    best = None
    ext = np.array(T["size"])
    tf, tc = T["filled"], T["colour"]
    tsum = tf.sum()
    for R in range(4):
        size = np.array(design["occ"].shape) * P
        size = size if R % 2 == 0 else size[[2, 1, 0]]
        for k in SIZES:
            f0, c0 = redraw(design, T["s"] * (size / ext).max() / k, R)
            ny = min(f0.shape[1], tf.shape[1])
            fsum = f0.sum()
            for dx in range(-f0.shape[0] + 1, tf.shape[0]):
                for dz in range(-f0.shape[2] + 1, tf.shape[2]):
                    x0, x1 = max(0, dx), min(tf.shape[0], dx + f0.shape[0])
                    z0, z1 = max(0, dz), min(tf.shape[2], dz + f0.shape[2])
                    a = f0[x0 - dx:x1 - dx, :ny, z0 - dz:z1 - dz]
                    b = tf[x0:x1, :ny, z0:z1]
                    lo_ = np.minimum(a, b)
                    m = lo_.sum()
                    same = lo_[c0[x0 - dx:x1 - dx, :ny, z0 - dz:z1 - dz] == tc[x0:x1, :ny, z0:z1]].sum()
                    hi = tsum + fsum - m
                    key = (same / hi, m / hi)
                    if best is None or key > best["_key"]:
                        best = {"_key": key, "turn": R * 90, "size": k, "shape": float(m / hi), "colour": float(same / max(1e-9, m)),
                                "both": float(same / hi), "_at": (R, k, dx, dz)}
    R, k, dx, dz = best["_at"]
    size = np.array(design["occ"].shape) * P
    size = size if R % 2 == 0 else size[[2, 1, 0]]
    f0, c0 = redraw(design, T["s"] * (size / ext).max() / k, R)
    f, c = np.zeros(tf.shape), np.full(tc.shape, -1, np.int32)
    x0, x1 = max(0, dx), min(tf.shape[0], dx + f0.shape[0])
    z0, z1 = max(0, dz), min(tf.shape[2], dz + f0.shape[2])
    ny = min(f0.shape[1], tf.shape[1])
    f[x0:x1, :ny, z0:z1] = f0[x0 - dx:x1 - dx, :ny, z0 - dz:z1 - dz]
    c[x0:x1, :ny, z0:z1] = c0[x0 - dx:x1 - dx, :ny, z0 - dz:z1 - dz]
    best.update(_f=f, _c=c, missing=float(np.clip(tf - f, 0, None).sum()), extra=float(fsum_extra(f0, f)))
    return best


def fsum_extra(f0, f) -> float:
    """Design volume that falls outside the target's grid (in cells)."""
    return max(0.0, float(f0.sum() - f.sum()))


# ---- showing the target and the comparison ---------------------------------------------------------------------------

def colour_names() -> dict:
    from bricknet.data import load_catalog

    return {code: name for name, code in load_catalog().color_to_code.items()}


@functools.lru_cache(maxsize=1)
def colour_rgb() -> dict:
    import brickagent

    rows = json.load(open(Path(brickagent.__file__).parent / "_data" / "v1" / "colors.json"))["colors"]
    return {r["code"]: tuple(int(r["hex"][i:i + 2], 16) for i in (1, 3, 5)) for r in rows}


def layer_text(fill, colour) -> str:
    """The grid layer by layer, top layer first. A cell is a letter (its colour) and a digit (how full, in tenths;
    9 = full); '..' is empty."""
    names = colour_names()
    codes = [c for c, _ in collections.Counter(colour[fill >= 0.1].tolist()).most_common() if c >= 0]
    letters = {c: "ABCDEFGHJKLMNPQRSTUVWXYZ"[i % 24] for i, c in enumerate(codes)}
    out = ["colours: " + ", ".join(f"{letters[c]} = {names.get(c, c)}" for c in codes),
           f"grid: {fill.shape[0]} cells in x, {fill.shape[2]} cells in z, {fill.shape[1]} layers. In every layer below, "
           "x runs across the line (x = 1 at the left) and z runs down the lines (z = 1 first)."]
    for j in range(fill.shape[1] - 1, -1, -1):
        rows = []
        for k in range(fill.shape[2]):
            rows.append(" ".join(f"{letters.get(int(colour[i, j, k]), '?')}{min(9, int(round(fill[i, j, k] * 10)))}"
                                 if fill[i, j, k] >= 0.1 else ".." for i in range(fill.shape[0])))
        if any(set(r) - set(". ") for r in rows):
            out.append(f"layer {j + 1} of {fill.shape[1]} (layer 1 is on the ground):\n" + "\n".join(rows))
    return "\n\n".join(out) + "\n"


def differences(r: dict, T: dict, top: int = 14) -> list:
    """The cells where a design is furthest from the target, in words."""
    names = colour_names()
    f, c, tf, tc = r["_f"], r["_c"], T["filled"], T["colour"]
    gap = np.where((c != tc) & (np.minimum(f, tf) > 0.3), np.maximum(f, tf), np.abs(f - tf))
    out = []
    for flat in np.argsort(gap.ravel())[::-1][:top]:
        i, j, k = np.unravel_index(flat, gap.shape)
        if gap[i, j, k] < 0.3:
            break
        want = f"{names.get(int(tc[i, j, k]), '?')} {tf[i, j, k]:.1f}" if tf[i, j, k] >= 0.1 else "empty"
        have = f"{names.get(int(c[i, j, k]), '?')} {f[i, j, k]:.1f}" if f[i, j, k] >= 0.1 else "empty"
        out.append(f"layer {j + 1}, x {i + 1}, z {k + 1}: target {want}, yours {have}")
    return out


VIEW_NAMES = ("top", "front", "back", "left", "right")


def _views(fill, colour) -> list:
    """Five flat views of a grid: what is seen first along each direction, and how opaque the line of sight is."""
    rgb = colour_rgb()
    out = []
    for axis, flip, name in ((1, True, "top"), (2, False, "front"), (2, True, "back"), (0, False, "left"), (0, True, "right")):
        f, c = np.moveaxis(fill, axis, 0), np.moveaxis(colour, axis, 0)
        if flip:
            f, c = f[::-1], c[::-1]
        seen = np.zeros(f.shape[1:] + (3,))
        clear = np.ones(f.shape[1:])
        for d in range(f.shape[0]):  # front to back
            col = np.array([rgb.get(int(v), (128, 128, 128)) for v in c[d].ravel()], float).reshape(f.shape[1:] + (3,))
            w = clear * f[d]
            seen += w[..., None] * col
            clear = clear * (1 - f[d])
        img = seen + clear[..., None] * np.array([205.0, 208, 214])
        if name == "top":      # [x, z] -> z down the picture, x across
            img, cell = img.transpose(1, 0, 2), (20, 20)
        elif axis == 2:        # [x, layer] -> layer up, x across
            img, cell = img.transpose(1, 0, 2)[::-1], (20, 8)
            img = img[:, ::-1] if flip else img
        else:                  # [layer, z] -> layer up, z across
            img, cell = img[::-1], (20, 8)
            img = img[:, ::-1] if not flip else img
        out.append((name, img, cell))
    return out


def picture(rows: list, path, unit: float = 1.0) -> None:
    """rows = [(label, fill, colour), ...]: the five flat views of each grid, one grid per row, same size cells."""
    from PIL import Image, ImageDraw

    sets = [(label, _views(f, c)) for label, f, c in rows]
    k = max(1.0, unit)
    tiles = []
    for label, views in sets:
        tiles.append([(name, Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(
            (max(1, int(img.shape[1] * cell[0] * k / 4)), max(1, int(img.shape[0] * cell[1] * k / 4))), Image.NEAREST))
            for name, img, cell in views])
    widths = [max(t[i][1].width for t in tiles) for i in range(5)]
    heights = [max(im.height for _, im in t) for t in tiles]
    pad, left = 14, 70
    W = left + sum(widths) + pad * 6
    H = 24 + sum(heights) + pad * (len(tiles) + 1)
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)
    x = left + pad
    for i, name in enumerate(VIEW_NAMES):
        d.text((x, 6), name, fill="black")
        x += widths[i] + pad
    y = 24 + pad
    for (label, _), t, h in zip(sets, tiles, heights):
        d.text((6, y + h // 2 - 6), label, fill="black")
        x = left + pad
        for i, (_, im) in enumerate(t):
            sheet.paste(im, (x, y + (h - im.height) // 2))
            x += widths[i] + pad
        y += h + pad
    sheet.save(path)
