"""The look of a model as N one-colour blocks, in 3D (the 3D version of 方案五). No model is called.

    ../.venv-brick/bin/python blocks3d.py 6695-1 41616-1 21011-1

Two steps, on the surface that can be seen from outside:
  1. a fixed edge-preserving blur of the surface colours (bilateral: a place is averaged only with nearby places of
     similar colour). Its strength, SHARE of the model's longest side, never depends on the part limit.
  2. neighbouring areas are merged, the two most alike first (Ward's cost: area x colour difference squared), until
     N areas are left. N is the part limit. A model that is the same on both sides of a middle plane is merged on one
     half only and mirrored, so the two halves cannot come out differently.
The surface is taken in cells of CELL LDU; pictures are drawn at the full 2 LDU.

blocks(path, limits) -> {limit: {"labels": per-cell block number, "table": [{colour, share, where}, ...]}}
"""

import heapq
import json
import sys

import numpy as np
from scipy import ndimage, sparse
from scipy.spatial import cKDTree

import coarse as C
import look as L

SHARE = 0.03                     # blur radius as a share of the longest side
RANGE = 0.12                     # how different two colours may be and still be averaged (share of black-to-white)
CELL = np.array([4.0, 4.0, 4.0])  # LDU; an eye of a figure is five cells wide


def surface(m: dict) -> dict:
    lev = L.level(m, CELL)
    at = np.argwhere(lev["cnt"] > 0)
    return {"lev": lev, "at": at, "colour": lev["rgb"][tuple(at.T)].copy(), "amount": lev["cnt"][tuple(at.T)].astype(float),
            "shape": lev["alpha"].shape}


def bilateral(s: dict, rounds: int = 3) -> np.ndarray:
    """Surface colours after the fixed blur."""
    pos = s["at"] * CELL
    sigma = SHARE * (np.array(s["shape"]) * CELL).max()
    pairs = cKDTree(pos).query_pairs(2 * sigma, output_type="ndarray")
    i = np.r_[pairs[:, 0], pairs[:, 1]]
    j = np.r_[pairs[:, 1], pairs[:, 0]]
    near = np.exp(-((pos[i] - pos[j]) ** 2).sum(1) / (2 * sigma ** 2))
    c, n = s["colour"].copy(), len(pos)
    for _ in range(rounds):
        alike = np.exp(-(((c[i] - c[j]) / 441.7) ** 2).sum(1) / (2 * RANGE ** 2))
        w = sparse.csr_matrix((near * alike * s["amount"][j], (i, j)), shape=(n, n))
        c = (w @ c + s["amount"][:, None] * c) / (np.asarray(w.sum(1)).ravel() + s["amount"])[:, None]
    return c


def neighbours(at: np.ndarray, shape) -> np.ndarray:
    """Pairs of surface cells that touch (faces, edges or corners)."""
    ident = -np.ones(shape, int)
    ident[tuple(at.T)] = np.arange(len(at))
    out = []
    for d in [(a, b, c) for a in (0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if (a, b, c) > (0, 0, 0)]:
        to = at + d
        ok = ((to >= 0) & (to < np.array(shape))).all(1)
        other = np.where(ok, ident[tuple(np.clip(to, 0, np.array(shape) - 1).T)], -1)
        keep = other >= 0
        out.append(np.stack([np.flatnonzero(keep), other[keep]], 1))
    return np.concatenate(out)


def merge(colour: np.ndarray, amount: np.ndarray, edges: np.ndarray, wanted) -> dict:
    """Merge neighbouring areas, the cheapest pair first, and return the area number of every cell for every number
    of areas in `wanted`.

    Tried and dropped (30 Nov 2026): doing all equal-cost merges in one step, so that mirrored input would give
    mirrored output by itself. On this data it changes nothing: the sampled surface is never exactly the same on both
    sides, so two mirrored merges never cost exactly the same, and calling nearly equal costs equal (2%, 10%, 30%)
    made the result no more mirrored. The mirrored result comes from blocks() merging one half and mirroring it."""
    n = len(colour)
    total = [colour[k] / 255.0 * amount[k] for k in range(n)]
    weight = list(amount)
    near = [set() for _ in range(n)]
    for a, b in edges:
        near[a].add(int(b))
        near[b].add(int(a))
    members = {k: [k] for k in range(n)}
    alive = set(range(n))

    def cost(a, b):
        d = total[a] / weight[a] - total[b] / weight[b]
        return weight[a] * weight[b] / (weight[a] + weight[b]) * float(d @ d)

    heap = [(cost(a, b), a, b) for a in range(n) for b in near[a] if a < b]
    heapq.heapify(heap)
    wanted = sorted(set(min(k, n) for k in wanted), reverse=True)
    out = {}

    def snapshot(k):
        lab = np.zeros(n, int)
        for j, a in enumerate(alive):
            lab[members[a]] = j
        out[k] = lab

    while wanted and len(alive) > wanted[-1]:
        while wanted and len(alive) == wanted[0]:
            snapshot(wanted.pop(0))
        if not heap:
            break
        c, a, b = heapq.heappop(heap)
        if a not in alive or b not in alive or abs(c - cost(a, b)) > 1e-9 * max(1.0, c):
            continue
        total.append(total[a] + total[b])
        weight.append(weight[a] + weight[b])
        new = len(total) - 1
        near.append((near[a] | near[b]) - {a, b})
        members[new] = members.pop(a) + members.pop(b)
        alive -= {a, b}
        for q in near[new]:
            near[q] -= {a, b}
            near[q].add(new)
            heapq.heappush(heap, (cost(new, q), min(new, q), max(new, q)))
        alive.add(new)
    for k in wanted:                      # fewer separate pieces than asked for: as far as merging can go
        snapshot(k)
    return out


def visible(s: dict) -> np.ndarray:
    """From how many of five sides (top, and the four around) each surface cell is the first thing seen."""
    solid = s["lev"]["alpha"] > 0.3
    seen = np.zeros(s["shape"], int)
    for axis, flip in ((1, True), (0, False), (0, True), (2, False), (2, True)):
        g = np.flip(solid, axis) if flip else solid
        first = g & (np.cumsum(g, axis=axis) == 1)
        seen += np.flip(first, axis) if flip else first
    return seen[tuple(s["at"].T)]


def connected(at: np.ndarray, edges: np.ndarray) -> np.ndarray:
    """The touching pairs plus, for every separate patch of surface, one link to the nearest other surface, so that a
    speck seen through a gap can be merged into what is next to it instead of staying a block of its own."""
    from scipy.sparse.csgraph import connected_components

    n = len(at)
    extra = []
    while True:
        e = np.concatenate([edges, np.array(extra, int).reshape(-1, 2)])
        num, comp = connected_components(sparse.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False)
        if num == 1:
            return e
        sizes = np.bincount(comp)
        main = np.argmax(sizes)
        tree = cKDTree(at[comp == main])
        main_ids = np.flatnonzero(comp == main)
        for c in range(num):
            if c == main:
                continue
            ids = np.flatnonzero(comp == c)
            d, j = tree.query(at[ids])
            k = np.argmin(d)
            extra.append((ids[k], main_ids[j[k]]))


def mirror_plane(s: dict, colour: np.ndarray):
    """(axis, t): the model is the same on both sides of a plane across a horizontal axis, cell x pairing with t - x.
    The plane need not be in the middle of the bounding box (a bag on one side moves the box, not the plane).
    None if there is no such plane."""
    ident = -np.ones(s["shape"], int)
    ident[tuple(s["at"].T)] = np.arange(len(s["at"]))
    best = None
    for axis in (0, 2):
        size = s["shape"][axis]
        for t in range(size - 1 - max(2, size // 5), size + max(2, size // 5)):
            to = s["at"].copy()
            to[:, axis] = t - to[:, axis]
            ok = (to[:, axis] >= 0) & (to[:, axis] < size)
            twin = np.where(ok, ident[tuple(np.clip(to, 0, np.array(s["shape"]) - 1).T)], -1)
            has = twin >= 0
            share = has.mean()
            if share < 0.8:
                continue
            diff = float(np.abs(colour[has] - colour[twin[has]]).mean())
            if diff < 25 and (best is None or share > best[2]):
                best = (axis, t, share, twin)
    return best


def blocks(m: dict, limits) -> dict:
    s = surface(m)
    soft = bilateral(s)
    at, shape = s["at"], s["shape"]
    weight = s["amount"] * np.where(visible(s) > 0, 1.0, 0.05)   # what no side shows hardly counts
    edges = connected(at, neighbours(at, shape))
    plane = mirror_plane(s, soft)
    out = {"surface": s, "soft": soft, "weight": weight, "mirror": None if plane is None else (plane[0], plane[1]), "levels": {}}
    n = len(at)
    if plane is None:
        labs = merge(soft, weight, edges, limits)
        for k in limits:
            out["levels"][k] = labs[min(k, n)]
        return out
    axis, t, _, twin = plane
    side = 2 * at[:, axis] - t                      # < 0 one side, 0 on the plane, > 0 the other side
    rep = np.where((twin >= 0) & (side > 0), twin, np.arange(n))   # every pair is stood for by its cell on the first side
    nodes, node_of = np.unique(rep, return_inverse=True)
    col = np.zeros((len(nodes), 3))
    wgt = np.zeros(len(nodes))
    np.add.at(col, node_of, soft * weight[:, None])
    np.add.at(wgt, node_of, weight)
    col = col / wgt[:, None]
    e = np.stack([node_of[edges[:, 0]], node_of[edges[:, 1]]], 1)
    e = np.unique(np.sort(e[e[:, 0] != e[:, 1]], axis=1), axis=0)
    snaps = merge(col, wgt, e, range(1, max(limits) + 1))
    single = np.zeros(len(nodes), bool)             # a node that is not doubled by the mirror
    np.logical_or.at(single, node_of, (twin < 0) | (np.abs(side) <= 1))
    paired = np.zeros(len(nodes), bool)
    np.logical_or.at(paired, node_of, (twin >= 0) & (side != 0))
    for k in limits:
        best = None
        for kh in sorted(snaps):
            lab = snaps[kh]
            once = np.zeros(lab.max() + 1, bool)    # the block touches the plane, or has no mirror image at all
            np.logical_or.at(once, lab, single)
            twice = np.zeros(lab.max() + 1, bool)
            np.logical_or.at(twice, lab, paired)
            double = twice & ~once
            if (lab.max() + 1) + int(double.sum()) <= k:
                full = lab[node_of]
                far = double[full] & (side > 0)
                best = np.where(far, full + lab.max() + 1, full)
        if best is None:
            best = snaps[min(snaps)][node_of]
        out["levels"][k] = np.unique(best, return_inverse=True)[1]
    return out


def table(res: dict, lab: np.ndarray, codes) -> list:
    """Every block: its colour (nearest colour of the model's own parts), its share of the visible surface, and where it
    is as shares of the model's width (x), height and depth (z), largest first."""
    s = res["surface"]
    names, rgbs = C.colour_names(), C.colour_rgb()
    own = np.array([rgbs.get(int(c), (128, 128, 128)) for c in codes], float)
    ext = np.array(s["shape"])
    rows = []
    for j in range(lab.max() + 1):
        mine = lab == j
        mean = (res["soft"][mine] * res["weight"][mine, None]).sum(0) / res["weight"][mine].sum()
        code = int(codes[np.argmin(np.linalg.norm(own - mean, axis=1))])
        lo, hi = s["at"][mine].min(0) / ext, (s["at"][mine].max(0) + 1) / ext
        rows.append({"colour": names.get(code, str(code)), "share": round(float(res["weight"][mine].sum() / res["weight"].sum()), 3),
                     "x": [round(float(lo[0]), 2), round(float(hi[0]), 2)], "height": [round(float(lo[1]), 2), round(float(hi[1]), 2)],
                     "z": [round(float(lo[2]), 2), round(float(hi[2]), 2)], "rgb": [int(v) for v in mean]})
    return sorted(rows, key=lambda r: -r["share"])


def painted(m: dict, res: dict, colours: np.ndarray):
    """A full-resolution (2 LDU) colour volume in which every surface voxel has the colour of its surface cell."""
    s = res["surface"]
    grid = np.zeros(s["shape"] + (3,))
    grid[tuple(s["at"].T)] = colours
    known = np.zeros(s["shape"], bool)
    known[tuple(s["at"].T)] = True
    near = ndimage.distance_transform_edt(~known, return_indices=True)[1]
    grid = grid[near[0], near[1], near[2]]
    fine = L.level(m, np.array([C.P, C.P, C.P]))
    lev = s["lev"]
    idx = [np.clip(np.floor(((np.arange(fine["alpha"].shape[a]) + 0.5) * C.P + lev["off"][a]) / CELL[a]).astype(int), 0, s["shape"][a] - 1)
           for a in range(3)]
    I, J, K = np.meshgrid(*idx, indexing="ij")
    return fine, grid[I, J, K]


SIDES = (("top", "from above"), ("front", "from -z"), ("back", "from +z"), ("left", "from -x"), ("right", "from +x"))


def write_views(alpha, rgb, path) -> None:
    """The five flat views of a colour volume in one row, each with its name above it."""
    write_sides({n: (c, col) for n, c, col in L.views(alpha, rgb)}, path)


def write_sides(got: dict, path) -> None:
    """The five flat views {name: (coverage, colour)} in one row, each with its name above it."""
    from PIL import Image, ImageDraw

    grey = np.array([205.0, 208, 214])
    longest = max(max(c.shape) for c, _ in got.values()) + 2 * int(round(20 / C.P))
    k = max(2, min(5, int(round(520 / longest))))
    tiles = []
    for key, label in SIDES:
        c, col = got[key]
        img = c[..., None] * col + (1 - c[..., None]) * grey
        m = int(round(20 / C.P))            # one stud of background all round, so what is at the very edge shows
        img = np.pad(img, ((m, m), (m, m), (0, 0)), constant_values=0) + np.pad(np.zeros(img.shape[:2]), m, constant_values=1)[..., None] * grey
        t = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        tiles.append((label, t.resize((t.width * k, t.height * k), Image.NEAREST)))
    pad = 14
    sheet = Image.new("RGB", (pad + sum(t.width + pad for _, t in tiles), 22 + max(t.height for _, t in tiles) + pad), "white")
    d = ImageDraw.Draw(sheet)
    x = pad
    for label, t in tiles:
        d.text((x, 5), label, fill="black")
        sheet.paste(t, (x, 22))
        x += t.width + pad
    sheet.save(path)


def write_target(model_file, limit: int, out_dir) -> dict:
    """blurred.png and blocks.png for one model and one part limit. Pictures only: a table with a share per area
    was read by the agent as a ranking (it left out the helicopter's tail rotor, 2% of the surface)."""
    from pathlib import Path

    out_dir = Path(out_dir)
    m = L.prepare(C.voxels(model_file))
    res = blocks(m, [limit])
    lab = res["levels"][limit]
    codes = np.unique(m["col"][m["ext"]])
    fine, soft = painted(m, res, res["soft"])
    write_views(fine["alpha"], soft, out_dir / "blurred.png")
    mean = np.zeros((lab.max() + 1, 3))
    for j in range(lab.max() + 1):
        mean[j] = (res["soft"][lab == j] * res["weight"][lab == j, None]).sum(0) / res["weight"][lab == j].sum()
    write_views(fine["alpha"], painted(m, res, mean[lab])[1], out_dir / "blocks.png")
    return {"kind": "blocks", "areas": int(lab.max() + 1)}


def main():
    from PIL import Image, ImageDraw

    import task as T
    from blur_gauss import font, tile

    out_dir = T.DATA / "budget_runs" / "guided1" / "blocks3d"
    out_dir.mkdir(exist_ok=True)
    levels = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))
    main_view = {"6695-1": ("left", "top"), "41616-1": ("front", "left"), "21011-1": ("front", "top")}
    big, small = font(20), font(14)
    width, pad, top = 250, 18, 70
    sheets = {0: [], 1: []}
    for name in sys.argv[1:]:
        f = T.facts(name)
        vox = C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd")
        m = L.prepare(vox)
        ks = [int(np.ceil(f["n"] / share)) for share, _ in levels]
        res = blocks(m, ks)
        s = res["surface"]
        codes = np.unique(m["col"][m["ext"]])
        fine, soft_full = painted(m, res, res["soft"])
        cols = [("原作\n%d 个零件" % f["n"], fine["rgb"]), ("固定的模糊（保边）", soft_full)]
        for (share, label), k in zip(levels, ks):
            lab = res["levels"][k]
            mean = np.zeros((lab.max() + 1, 3))
            for j in range(lab.max() + 1):
                mean[j] = (res["soft"][lab == j] * res["weight"][lab == j, None]).sum(0) / res["weight"][lab == j].sum()
            cols.append((f"{label}\n{lab.max() + 1} 块", painted(m, res, mean[lab])[1]))
            json.dump({"file": name, "limit": k, "blocks": table(res, lab, codes)}, open(out_dir / f"{name}_{k}.json", "w"), ensure_ascii=False, indent=1)
        for which in (0, 1):
            want = main_view.get(name, ("front", "left"))[which]
            row = []
            for label, rgb in cols:
                _, cover, colour = next(v for v in L.views(fine["alpha"], rgb) if v[0] == want)
                row.append((label, tile(cover, colour, (C.P, C.P), width * 20 / (cover.shape[1] * C.P))))
            sheets[which].append(row)
        print(name, "surface cells", len(s["at"]), "| mirror plane (axis, t)", res["mirror"], "| blocks", [int(res["levels"][k].max() + 1) for k in ks], flush=True)
    for which, title in ((0, "方案五（立体）：主要的一面"), (1, "方案五（立体）：同一批色块，换一面看")):
        rows = sheets[which]
        W = pad + 5 * (width + pad)
        H = top + sum(max(t.height for _, t in row) + 52 + pad for row in rows)
        sheet = Image.new("RGB", (W, H), "white")
        dr = ImageDraw.Draw(sheet)
        dr.text((pad, 14), title, fill="black", font=big)
        y = top
        for row in rows:
            h = max(t.height for _, t in row)
            for i, (lab, t) in enumerate(row):
                x = pad + i * (width + pad)
                sheet.paste(t, (x, y + (h - t.height) // 2))
                dr.multiline_text((x, y + h + 6), lab, fill="black", font=small, spacing=3)
            y += h + 52 + pad
        sheet.save(out_dir / f"view_{which + 1}.png")
        print(out_dir / f"view_{which + 1}.png", sheet.size)


if __name__ == "__main__":
    main()
