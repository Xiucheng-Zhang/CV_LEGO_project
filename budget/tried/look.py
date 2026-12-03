"""Appearance only: the look of a model at a given level of detail, what that level of detail removes, and how
close a design's look is to it. The inside of a model plays no part here.

    prepare(vox)                 the fine grid with the surface that touches the outside air marked
    level(m, cell)               the standard pre-filtered colour volume (3D mip-map): per cell, how full it is and the
                                 AVERAGE colour of the outside surface in it (nothing is decided by majority)
    views(alpha, rgb)            what that volume looks like from the top, front, back, left and right
    details(m, s, k)             the k strongest things the averaging at shrink factor s removes: connected patches of
                                 the fine level whose colour differs most from the coarse cell they fall into
    compare(design, original, s) agreement of the two looks in the five views, 0..1 (after fitting turn, size, position)

Everything is plain computation on the voxel grid of coarse.voxels(); no model is called.
"""

import numpy as np
from scipy import ndimage

import coarse as C

P = C.P
VIEW_NAMES = ("top", "front", "back", "left", "right")
BACKGROUND = np.array([205.0, 208, 214])


def _lut() -> np.ndarray:
    rgb = C.colour_rgb()
    lut = np.full((max(rgb) + 2, 3), 128.0)
    for code, v in rgb.items():
        lut[code] = v
    return lut


def prepare(vox: dict) -> dict:
    occ, col = vox["occ"][:, ::-1, :], vox["col"][:, ::-1, :]  # layers from the ground up
    air, _ = ndimage.label(np.pad(~occ, 1, constant_values=True))
    outside = (air == air[0, 0, 0])[1:-1, 1:-1, 1:-1]
    ext = occ & ndimage.binary_dilation(outside) & (col >= 0)   # material next to the outside air
    return {"occ": occ, "col": col, "ext": ext, "n": vox["n"], "pid": vox["pid"][:, ::-1, :] if "pid" in vox else None}


def level(m: dict, cell, R: int = 0, dims=None, shift=(0, 0)) -> dict:
    """The model averaged over cells of size `cell` (LDU; x, height, z). With `dims` it is drawn on a grid of that
    size, `shift` cells from the position where it would be centred; what falls outside is counted in `lost`."""
    occ, col, ext = (np.rot90(m[k], R, axes=(0, 2)) if R else m[k] for k in ("occ", "col", "ext"))
    cell = np.asarray(cell, float)
    size = np.array(occ.shape) * P
    own = np.maximum(1, np.ceil(size / cell - 1e-6).astype(int))
    n = own if dims is None else np.array(dims)
    off = np.array([(own[0] * cell[0] - size[0]) / 2 + shift[0] * cell[0], 0.0, (own[2] * cell[2] - size[2]) / 2 + shift[1] * cell[2]])
    idx = [np.floor(((np.arange(occ.shape[k]) + 0.5) * P + off[k]) / cell[k]).astype(int) for k in range(3)]
    ok = [(idx[k] >= 0) & (idx[k] < n[k]) for k in range(3)]
    I, J, K = np.meshgrid(*[np.clip(idx[k], 0, n[k] - 1) for k in range(3)], indexing="ij")
    inside = ok[0][:, None, None] & ok[1][None, :, None] & ok[2][None, None, :]
    alpha = np.zeros(n)
    sel = occ & inside
    np.add.at(alpha, (I[sel], J[sel], K[sel]), 1)
    alpha = np.minimum(1.0, alpha / np.prod(cell / P))
    rgb, cnt = np.zeros(tuple(n) + (3,)), np.zeros(n)
    sel = ext & inside
    np.add.at(rgb, (I[sel], J[sel], K[sel]), _lut()[col[sel]])
    np.add.at(cnt, (I[sel], J[sel], K[sel]), 1)
    rgb = rgb / np.maximum(cnt, 1)[..., None]
    code = np.full(n, -1, np.int32)                      # the most common surface colour, for naming things only
    if sel.any():
        flat = np.ravel_multi_index((I[sel], J[sel], K[sel]), n).astype(np.int64)
        uniq, inv = np.unique(col[sel], return_inverse=True)
        key, c = np.unique(flat * len(uniq) + inv, return_counts=True)
        cid, ci = key // len(uniq), key % len(uniq)
        last = np.lexsort((c, cid))
        ends = np.r_[np.flatnonzero(np.diff(cid[last])), len(last) - 1]
        code.flat[cid[last][ends]] = uniq[ci[last][ends]]
    return {"alpha": alpha, "rgb": rgb, "cnt": cnt, "code": code, "cell": cell, "off": off,
            "lost": float(1 - (occ & inside).sum() / max(1, occ.sum()))}


def views(alpha, rgb) -> list:
    """(name, coverage[h, w], colour[h, w, 3]) for the five sides; nearer cells hide farther ones by how full they are."""
    out = []
    for name, axis, flip in (("top", 1, True), ("front", 2, False), ("back", 2, True), ("left", 0, False), ("right", 0, True)):
        a, c = np.moveaxis(alpha, axis, 0), np.moveaxis(rgb, axis, 0)
        if flip:
            a, c = a[::-1], c[::-1]
        seen, clear = np.zeros(a.shape[1:] + (3,)), np.ones(a.shape[1:])
        for d in range(a.shape[0]):
            seen += (clear * a[d])[..., None] * c[d]
            clear = clear * (1 - a[d])
        cover = 1 - clear
        colour = seen / np.maximum(cover, 1e-6)[..., None]
        if axis == 1:        # [x, z] -> z down the picture
            cover, colour = cover.T, colour.transpose(1, 0, 2)
        elif axis == 2:      # [x, layer] -> layer up
            cover, colour = cover.T[::-1], colour.transpose(1, 0, 2)[::-1]
            if flip:
                cover, colour = cover[:, ::-1], colour[:, ::-1]
        else:                # [layer, z] -> layer up
            cover, colour = cover[::-1], colour[::-1]
            if not flip:
                cover, colour = cover[:, ::-1], colour[:, ::-1]
        out.append((name, cover, colour))
    return out


def view_agreement(a: list, b: list) -> dict:
    """Per view: 1 - (difference in coverage and in colour) / (area covered by either); and the mean."""
    per = {}
    for (name, ca, ra), (_, cb, rb) in zip(a, b):
        diff = (np.abs(ca - cb) + np.abs(ca[..., None] * ra - cb[..., None] * rb).mean(-1) / 255.0) / 2
        per[name] = float(max(0.0, 1 - diff.sum() / max(1e-9, np.maximum(ca, cb).sum())))
    return {"views": per, "mean": float(np.mean(list(per.values())))}


def details(m: dict, s: float, k: int, floor: float = 0.25) -> dict:
    """What averaging at shrink factor s cannot keep, strongest first, found with the morphological top-hat transform
    (image minus its opening, closing minus image) whose window is one coarse cell. Done on the five views at twice the
    LEGO grid's resolution. Three kinds:
        sticks out   part of the outline narrower than a coarse cell (a statue on a roof, a wheel under a body, a rotor)
        opening      a gap in the outline narrower than a coarse cell (the passages of a gate, a window)
        spot         a patch inside the outline, narrower than a coarse cell, lighter or darker than what is around it
    Weight = strength x area (in stud faces). A thing seen from two opposite sides is named once."""
    cell = C.CELL / 2
    fine = level(m, cell)
    names, rgbs = C.colour_names(), C.colour_rgb()
    codes = np.array(sorted(rgbs))
    table = np.array([rgbs[c] for c in codes], float)
    found, shown = [], {}
    for name, cover, colour in views(fine["alpha"], fine["rgb"]):
        px = (cell[0], cell[2]) if name == "top" else (cell[0], cell[1]) if name in ("front", "back") else (cell[2], cell[1])
        big = (C.CELL[0] * s, C.CELL[2] * s) if name == "top" else (C.CELL[0] * s, C.CELL[1] * s) if name in ("front", "back") else (C.CELL[2] * s, C.CELL[1] * s)
        win = (max(2, int(np.ceil(big[1] / px[1]))), max(2, int(np.ceil(big[0] / px[0]))))     # rows, columns
        out_ = cover - ndimage.grey_opening(cover, size=win)
        gap = ndimage.grey_closing(cover, size=win) - cover
        gap[[0, -1], :] = 0
        gap[:, [0, -1]] = 0
        near = ndimage.distance_transform_edt(cover < 0.5, return_indices=True)[1]
        filled = colour[near[0], near[1]] / 255.0             # colour carried outwards, so the outline makes no spots
        spot = np.zeros(cover.shape)
        for ch in range(3):
            g = filled[..., ch]
            spot = np.maximum(spot, np.maximum(g - ndimage.grey_opening(g, size=win), ndimage.grey_closing(g, size=win) - g))
        spot = spot * (cover > 0.5) * (out_ < floor)
        strength = np.maximum(np.maximum(out_, gap), spot)
        kind = np.where(out_ >= np.maximum(gap, spot), 0, np.where(gap >= spot, 1, 2))
        shown[name] = (strength >= floor, cover, colour, px)
        for kk, label in enumerate(("sticks out", "opening", "spot")):
            lab, num = ndimage.label((strength >= floor) & (kind == kk), structure=np.ones((3, 3)))
            for b in range(1, num + 1):
                at = lab == b
                rows, cols = np.nonzero(at)
                mean = colour[at].mean(0)
                code = int(codes[np.argmin(np.linalg.norm(table - mean, axis=1))])
                h = cover.shape[0]
                found.append({"kind": label, "side": name, "colour": "" if label == "opening" else names.get(code, str(code)),
                              "weight": round(float(strength[at].sum() * px[0] * px[1] / 400.0), 2),
                              "area": round(float(at.sum() * px[0] * px[1] / 400.0), 1), "strength": round(float(strength[at].mean()), 2),
                              # where it is in the picture of that side, in coarse cells: columns from the left, rows from the bottom
                              "columns": [int(cols.min() * px[0] // big[0]) + 1, int(cols.max() * px[0] // big[0]) + 1],
                              "rows": [int((h - 1 - rows.max()) * px[1] // big[1]) + 1, int((h - 1 - rows.min()) * px[1] // big[1]) + 1],
                              "_span": (cols.min() / cover.shape[1], cols.max() / cover.shape[1], rows.min() / h, rows.max() / h)})
    found.sort(key=lambda d: -d["weight"])
    opposite = {"front": "back", "back": "front", "left": "right", "right": "left"}
    kept = []
    for d in found:
        def same(e):
            if e["kind"] != d["kind"] or e["colour"] != d["colour"] or opposite.get(e["side"]) != d["side"]:
                return False
            a0, a1, r0, r1 = d["_span"]
            b0, b1, q0, q1 = e["_span"]
            return (1 - a1) <= b1 + 0.05 and (1 - a0) >= b0 - 0.05 and r0 <= q1 + 0.05 and r1 >= q0 - 0.05   # mirrored overlap
        if any(same(e) for e in kept):
            continue
        kept.append(d)
        if len(kept) == k:
            break
    return {"list": kept, "shown": shown}


def budget_details(limit: int) -> int:
    """How many details to name for a part limit."""
    return int(np.clip(round(limit / 4), 4, 12))


def compare(design: dict, original: dict, vox_d: dict, vox_o: dict, s: float) -> dict:
    """Agreement of the design's look with the original's look at shrink factor s, on the original's coarse grid.
    The fit (quarter turn, size, position) is the one coarse.score finds; the looks are then compared view by view."""
    T = C.target(vox_o, s)
    fit = C.score(vox_d, T)
    R, k, dx, dz = fit["_at"]
    size = np.array(vox_d["occ"].shape) * P
    size = size if R % 2 == 0 else size[[2, 1, 0]]
    cell_d = C.CELL * s * (size / np.array(T["size"])).max() / k
    own = np.maximum(1, np.ceil(size / cell_d - 1e-6).astype(int))
    to = level(original, C.CELL * s)
    # coarse.redraw centres the design on its own grid and then places that grid dx, dz cells into the target's grid
    td = level(design, cell_d, R, dims=to["alpha"].shape, shift=(dx, dz))
    vo, vd = views(to["alpha"], to["rgb"]), views(td["alpha"], td["rgb"])
    ag = view_agreement(vo, vd)
    return {"look": ag["mean"] * (1 - td["lost"]), "views": ag["views"], "outside_grid": td["lost"], "turn": R * 90,
            "_target": to, "_design": td, "_fit": (R, cell_d, dx, dz)}


def picture(rows: list, path, unit: float = 2.0) -> None:
    """rows = [(label, alpha, rgb)]: the five views of each, one per row, on the usual grey background."""
    from PIL import Image, ImageDraw

    tiles = []
    for label, alpha, rgb, cell in rows:
        row = []
        for name, cover, colour in views(alpha, rgb):
            img = cover[..., None] * colour + (1 - cover[..., None]) * BACKGROUND
            w, h = (cell[0], cell[2]) if name == "top" else (cell[0], cell[1]) if name in ("front", "back") else (cell[2], cell[1])
            row.append(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(
                (max(1, int(img.shape[1] * w * unit / 20)), max(1, int(img.shape[0] * h * unit / 20))), Image.NEAREST))
        tiles.append((label, row))
    left = 190
    W = left + max(sum(t.width + 12 for t in row) for _, row in tiles)
    H = 22 + sum(max(t.height for t in row) + 14 for _, row in tiles)
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)
    d.text((left, 4), "top / front / back / left / right", fill="black")
    y = 22
    for label, row in tiles:
        d.text((6, y + 4), label, fill="black")
        x = left
        for t in row:
            sheet.paste(t, (x, y))
            x += t.width + 12
        y += max(t.height for t in row) + 14
    sheet.save(path)


def picture_details(found: dict, path, unit: float = 3.0) -> None:
    """The five fine views with everything faded except what `details` marked."""
    from PIL import Image

    tiles = []
    for name in VIEW_NAMES:
        mark, cover, colour, px = found["shown"][name]
        img = cover[..., None] * colour + (1 - cover[..., None]) * BACKGROUND
        img = np.where(mark[..., None], np.where(cover[..., None] > 0.5, img, np.array([230.0, 60, 60])), 0.25 * img + 0.75 * 255)
        tiles.append(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(
            (max(1, int(img.shape[1] * px[0] * unit / 20)), max(1, int(img.shape[0] * px[1] * unit / 20))), Image.NEAREST))
    sheet = Image.new("RGB", (sum(t.width + 12 for t in tiles), max(t.height for t in tiles)), "white")
    x = 0
    for t in tiles:
        sheet.paste(t, (x, 0))
        x += t.width + 12
    sheet.save(path)
