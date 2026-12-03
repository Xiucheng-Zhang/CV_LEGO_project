"""A LEGO model as geometry: its parts, their boxes and colours, and which part is seen where.

    read_parts(file)   every part of a flat LDraw file: (name, colour code, rotation, position)
    part_boxes(parts)  the bounding box of every part
    colour_table()     colour code -> (r, g, b)
    solid(file)        the model sampled on a fine grid: where there is material, and which part it belongs to

Units: LDraw (LDU). x and z are horizontal, -y is up. One stud is 20 LDU wide, one plate is 8 LDU high.
Part shapes come from BrickNet's convex collision shapes (one .cvx.obj per part, in the part's own frame).
Plain computation; no model is called.
"""

import functools
import json
from pathlib import Path

import numpy as np
from scipy import ndimage

PITCH = 2.0   # LDU between grid samples
WALL = 1.3    # LDU by which a part is thickened when it is sampled (see solid)


def read_parts(path) -> list:
    """(name, colour code, 3x3 rotation, position) of every part line of a flat LDraw file."""
    out = []
    for line in open(path, errors="replace"):
        t = line.split()
        if len(t) >= 15 and t[0] == "1":
            v = [float(x) for x in t[2:14]]
            name = " ".join(t[14:]).lower().replace("\\", "/").split("/")[-1]
            out.append((name[:-4] if name.endswith(".dat") else name, int(t[1]), np.array(v[3:]).reshape(3, 3), np.array(v[:3])))
    return out


def part_boxes(parts) -> np.ndarray:
    """World bounding box of every part: [n, 2, 3] (low corner, high corner)."""
    from brickagent import catalog

    out = []
    for name, _, R, t in parts:
        try:
            lo, hi = catalog.measure(catalog.resolve(name))
        except Exception:  # noqa: BLE001 - a part BrickAgent cannot measure: the size of a 1 x 1 brick
            lo, hi = (-10, -4, -10), (10, 24, 10)
        corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ R.T + t
        out.append([corners.min(0), corners.max(0)])
    return np.array(out)


@functools.lru_cache(maxsize=1)
def colour_table() -> dict:
    import brickagent

    rows = json.load(open(Path(brickagent.__file__).parent / "_data" / "v1" / "colors.json"))["colors"]
    return {r["code"]: tuple(int(r["hex"][i:i + 2], 16) for i in (1, 3, 5)) for r in rows}


def part_colours(parts) -> np.ndarray:
    """The colour of every part: [n, 3], 0..255. A colour BrickAgent does not list is drawn mid grey."""
    table = colour_table()
    return np.array([table.get(code, (128, 128, 128)) for _, code, _, _ in parts], float)


@functools.lru_cache(maxsize=None)
def _convex_pieces(name: str) -> list:
    """The part as convex pieces in its own frame: (A, b, low, high) with A x + b <= 0 inside."""
    from bricknet.collision import data_dir
    from scipy.spatial import ConvexHull, QhullError

    from brickagent import catalog

    names = [name]
    try:
        names.append(catalog.resolve(name))
    except Exception:  # noqa: BLE001
        pass
    shape = next((data_dir() / "cvx" / f"{n}.cvx.obj" for n in names if (data_dir() / "cvx" / f"{n}.cvx.obj").exists()), None)
    groups = []
    if shape is not None:
        cur = []
        for line in open(shape):
            if line.startswith("o "):
                cur = []
                groups.append(cur)
            elif line.startswith("v "):
                if not groups:
                    groups.append(cur)
                cur.append([float(x) for x in line.split()[1:4]])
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


def solid(path) -> dict:
    """The model on a grid of PITCH, indexed [x, layer from the ground up, z].

        filled  where there is material; the hollows inside bricks and inside the model count as material
        part    the index of the part a cell belongs to, -1 where there is none
        seen    per part: does it show any surface to the air around the model
        low     the low corner of the grid in world coordinates; world y runs downward, so layer j of the grid is
                the (number of layers - 1 - j)-th cell from `low` along y
    """
    parts = read_parts(path)
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    placed = []
    for index, (name, _, R, t) in enumerate(parts):
        for A, b, plo, phi in _convex_pieces(name):
            corners = np.array([[x, y, z] for x in (plo[0], phi[0]) for y in (plo[1], phi[1]) for z in (plo[2], phi[2])]) @ R.T + t
            Aw = A @ np.linalg.inv(R)
            placed.append((Aw, b - Aw @ t, corners.min(0), corners.max(0), index))
            lo, hi = np.minimum(lo, corners.min(0)), np.maximum(hi, corners.max(0))
    lo = np.floor(lo / PITCH) * PITCH
    shape = np.maximum(1, np.ceil((hi - lo) / PITCH).astype(int))
    shell = np.zeros(shape, bool)
    part = np.full(shape, -1, np.int32)
    for Aw, bw, plo, phi, index in placed:
        i0 = np.maximum(0, np.floor((plo - WALL - lo) / PITCH).astype(int))
        i1 = np.minimum(shape, np.ceil((phi + WALL - lo) / PITCH).astype(int))
        if (i1 <= i0).any():
            continue
        axes = [lo[k] + (np.arange(i0[k], i1[k]) + 0.5) * PITCH for k in range(3)]
        points = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
        # within WALL of the piece: BrickNet's collision shapes are slightly shrunk and a brick's wall is thinner than
        # a grid cell, so a strict test leaves bricks as frames one can see through
        inside = ((points @ Aw.T + bw) <= WALL).all(1).reshape([len(a) for a in axes])
        sl = tuple(slice(i0[k], i1[k]) for k in range(3))
        shell[sl] |= inside
        part[sl][inside] = index
    filled = shell.copy()
    for k in (0, 2):  # closed in by material on both sides along x and along z ...
        ahead = np.maximum.accumulate(shell, axis=k)
        behind = np.flip(np.maximum.accumulate(np.flip(shell, k), axis=k), k)
        filled = (ahead & behind) if k == 0 else (filled & ahead & behind)
    filled = shell | (filled & np.maximum.accumulate(shell, axis=1))  # ... and by material above; the ground closes it below
    filled, part = filled[:, ::-1, :], part[:, ::-1, :]               # layers from the ground up
    air, _ = ndimage.label(np.pad(~filled, 1, constant_values=True))
    outside = (air == air[0, 0, 0])[1:-1, 1:-1, 1:-1]
    surface = filled & ndimage.binary_dilation(outside) & (part >= 0)  # material next to the air around the model
    seen = np.bincount(part[surface], minlength=len(parts)) > 0
    return {"filled": filled, "part": part, "seen": seen, "low": lo, "parts": parts}
