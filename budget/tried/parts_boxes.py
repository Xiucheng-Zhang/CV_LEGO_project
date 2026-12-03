"""The original as N one-colour boxes: its shape gets coarser as N gets smaller. No model is called.

    ../.venv-brick/bin/python parts_boxes.py 6695-1 41616-1 21011-1

Unit: the model's own parts, each as its bounding box with its colour.
Step: merge two neighbouring groups into ONE box (the box around both), the cheapest pair first, until at most N boxes
are left (N = the part limit). Unlike merging colours only, every level needs merges: n parts have to become N boxes.
Cost of a merge, in stud-cubes:
    the empty space the common box adds                                  (the shape gets less exact)
  + COLOUR x volume_a x volume_b / (volume_a + volume_b) x colour difference squared   (two colours become one)
Merges that cost the same are done in the same step, so mirrored parts share one fate.
"""

import sys

import numpy as np

import coarse as C
import look as L
import task as T
from parts_merge import boxes, seen_parts

COLOUR = 3.0      # how much a colour change weighs against added empty space
STUD3 = 8000.0    # LDU^3 in a cube one stud wide


def vol(b) -> float:
    return float(np.prod(b[1] - b[0])) / STUD3


def merge_boxes(model_file, limits, touch: float = 1.5) -> dict:
    parts = C.read_parts(model_file)
    box = boxes(parts)
    rgbs = C.colour_rgb()
    colour = np.array([rgbs.get(p[1], (128, 128, 128)) for p in parts], float) / 255.0
    seen = seen_parts(model_file)
    use = [int(i) for i in np.flatnonzero(seen)]
    g = {i: {"parts": [i], "box": box[i].copy(), "fill": vol(box[i])} for i in use}

    def mean(a):
        w = np.array([vol(box[i]) for i in g[a]["parts"]])
        return (colour[g[a]["parts"]] * w[:, None]).sum(0) / w.sum()

    def gap(a, b):
        return float(np.maximum(0, np.maximum(g[a]["box"][0] - g[b]["box"][1], g[b]["box"][0] - g[a]["box"][1])).max())

    out = {}
    wanted = sorted(set(limits), reverse=True)

    def snapshot(k):
        out[k] = [{"box": v["box"].copy(), "parts": list(v["parts"])} for v in g.values()]

    while wanted:
        while wanted and len(g) <= wanted[0]:
            snapshot(wanted.pop(0))
        if not wanted or len(g) <= 1:
            break
        keys = sorted(g)
        col = {a: mean(a) for a in keys}
        costs = []
        nearest = (np.inf, None, None)
        for x, a in enumerate(keys):
            for b in keys[x + 1:]:
                d = gap(a, b)
                if d > touch:
                    if d < nearest[0]:
                        nearest = (d, a, b)
                    continue
                joint = np.array([np.minimum(g[a]["box"][0], g[b]["box"][0]), np.maximum(g[a]["box"][1], g[b]["box"][1])])
                fa, fb = g[a]["fill"], g[b]["fill"]
                empty = max(0.0, vol(joint) - fa - fb)
                costs.append((empty + COLOUR * fa * fb / (fa + fb) * float(((col[a] - col[b]) ** 2).sum()), a, b))
        if not costs:                      # nothing touches any more: join the two nearest groups
            costs = [(0.0, nearest[1], nearest[2])]
        low = min(c for c, _, _ in costs)
        root = {}

        def find(x):
            while root.get(x, x) != x:
                x = root[x]
            return x

        for c, a, b in costs:
            if c <= low * (1 + 1e-9) + 1e-9:
                ra, rb = find(a), find(b)
                if ra != rb:
                    root[max(ra, rb)] = min(ra, rb)
        for a in keys:
            r = find(a)
            if r != a:
                g[r]["box"] = np.array([np.minimum(g[r]["box"][0], g[a]["box"][0]), np.maximum(g[r]["box"][1], g[a]["box"][1])])
                g[r]["fill"] = min(vol(g[r]["box"]), g[r]["fill"] + g[a]["fill"])
                g[r]["parts"] += g.pop(a)["parts"]
    for k in wanted:
        snapshot(k)
    return {"parts": parts, "box": box, "seen": seen, "levels": out}


def paint(res: dict, level: list, frame: dict):
    """The boxes of one level as a colour volume on the frame of coarse.voxels (largest box first, small ones on top)."""
    parts, box = res["parts"], res["box"]
    rgbs = C.colour_rgb()
    shape = frame["occ"].shape
    alpha = np.zeros(shape)
    rgb = np.zeros(shape + (3,))
    for grp in sorted(level, key=lambda v: -vol(v["box"])):
        share = {}
        for i in grp["parts"]:
            share[parts[i][1]] = share.get(parts[i][1], 0) + vol(box[i])
        code = max(share, key=share.get)
        i0 = np.clip(np.round((grp["box"][0] - frame["lo"]) / C.P).astype(int), 0, np.array(shape))
        i1 = np.clip(np.round((grp["box"][1] - frame["lo"]) / C.P).astype(int), 0, np.array(shape))
        alpha[i0[0]:i1[0], i0[1]:i1[1], i0[2]:i1[2]] = 1
        rgb[i0[0]:i1[0], i0[1]:i1[1], i0[2]:i1[2]] = rgbs.get(code, (128, 128, 128))
    return alpha[:, ::-1, :], rgb[:, ::-1, :]      # layers from the ground up, like look.level


def main():
    from PIL import Image, ImageDraw

    from blur_gauss import font, tile

    out_dir = T.DATA / "budget_runs" / "guided1" / "parts_boxes"
    out_dir.mkdir(exist_ok=True)
    levels = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))
    views = {"6695-1": ("left",), "41616-1": ("front",), "21011-1": ("front",)}
    names = {"front": "正面", "left": "侧面", "top": "上面", "back": "背面", "right": "另一侧"}
    big, small = font(20), font(15)
    width, pad, top = 420, 16, 56
    for name in sys.argv[1:]:
        f = T.facts(name)
        src = T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"
        ks = [int(np.ceil(f["n"] / share)) for share, _ in levels]
        res = merge_boxes(src, ks)
        frame = C.voxels(src)
        m = L.prepare(frame)
        fine = L.level(m, np.array([C.P] * 3))
        cols = [(f"原作\n{f['n']} 个零件", fine["alpha"], fine["rgb"])]
        for (share, label), k in zip(levels, ks):
            a, rgb = paint(res, res["levels"][k], frame)
            cols.append((f"{label}（上限 {k}）\n{len(res['levels'][k])} 个方块", a, rgb))
        want = views.get(name, ("front",))
        rows = []
        for v in want:
            row = []
            for label, a, rgb in cols:
                _, cover, colour = next(x for x in L.views(a, rgb) if x[0] == v)
                row.append(tile(cover, colour, (C.P, C.P), width * 20 / (cover.shape[1] * C.P)))
            rows.append((names[v], row))
        H = top + sum(max(t.height for t in row) + pad for _, row in rows) + 50
        sheet = Image.new("RGB", (70 + len(cols) * (width + pad), H), "white")
        d = ImageDraw.Draw(sheet)
        d.text((pad, 14), f"零件并成 N 个方块：{f['name']}", fill="black", font=big)
        y = top
        for vname, row in rows:
            hh = max(t.height for t in row)
            d.text((pad, y + hh // 2 - 8), vname, fill="black", font=small)
            for i, t in enumerate(row):
                sheet.paste(t, (70 + i * (width + pad), y + (hh - t.height) // 2))
            y += hh + pad
        for i, (label, _, _) in enumerate(cols):
            d.multiline_text((70 + i * (width + pad), y), label, fill="black", font=small, spacing=3)
        sheet.save(out_dir / f"{name}.png")
        print(out_dir / f"{name}.png", sheet.size, "| boxes", [len(res["levels"][k]) for k in ks], flush=True)


if __name__ == "__main__":
    main()
