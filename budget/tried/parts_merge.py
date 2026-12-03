"""The look of a model simplified to N one-colour groups, with the model's own parts as the unit. No model is called.

    ../.venv-brick/bin/python parts_merge.py 6695-1 41616-1 21011-1

  1. Take the parts that can be seen from outside, each with its colour and its size.
  2. Merge neighbouring groups of parts, the cheapest first, until at most N groups are left (N = the part limit).
     Cost of merging two groups = size_a * size_b / (size_a + size_b) * (difference of their mean colours) squared:
     small and alike goes first, small but very different stays long. Merges that cost the same are done together.
  3. Give every group the colour that covers most of it, and render the model with those colours, with the same
     renderer and the same views as the pictures of the original.

Nothing is sampled, so a part's colour is exact and two mirrored parts are exactly alike: what happens to one happens
to the other, without looking for a mirror plane.
"""

import sys
import tempfile
from pathlib import Path

import numpy as np

import coarse as C
import look as L
import outside
import task as T


def boxes(parts) -> np.ndarray:
    """World bounding box of every part: (n, 2, 3)."""
    from brickagent import catalog

    out = []
    for stem, _, R, t in parts:
        try:
            lo, hi = catalog.measure(catalog.resolve(stem))
        except Exception:  # noqa: BLE001
            lo, hi = (-10, -4, -10), (10, 24, 10)
        corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ R.T + t
        out.append([corners.min(0), corners.max(0)])
    return np.array(out)


def seen_parts(model_file) -> np.ndarray:
    """Which parts show at least a little surface to the outside."""
    m = L.prepare(C.voxels(model_file))
    count = np.bincount(m["pid"][m["ext"]], minlength=m["n"])
    return count > 0


def groups(model_file, limits, touch: float = 1.5) -> dict:
    parts = C.read_parts(model_file)
    n = len(parts)
    box = boxes(parts)
    rgbs = C.colour_rgb()
    colour = np.array([rgbs.get(p[1], (128, 128, 128)) for p in parts], float) / 255.0
    side = box[:, 1] - box[:, 0]
    size = 2 * (side[:, 0] * side[:, 1] + side[:, 1] * side[:, 2] + side[:, 2] * side[:, 0]) / 400.0   # surface of the box, in stud faces
    seen = seen_parts(model_file)
    gap = np.maximum(0, np.maximum(box[:, None, 0] - box[None, :, 1], box[None, :, 0] - box[:, None, 1])).max(-1)   # distance between boxes
    use = np.flatnonzero(seen)
    member = {int(i): [int(i)] for i in use}                # group -> its parts
    link = {int(i): {int(j) for j in use if j != i and gap[i, j] <= touch} for i in use}
    # separate islands (a thing standing free, a part hanging by something unseen): one link to the nearest other part
    while True:
        label, todo, k = {}, list(member), 0
        for start in todo:
            if start in label:
                continue
            stack = [start]
            label[start] = k
            while stack:
                for q in link[stack.pop()]:
                    if q not in label:
                        label[q] = k
                        stack.append(q)
            k += 1
        if k <= 1:
            break
        first = [i for i in member if label[i] == 0]
        rest = [i for i in member if label[i] != 0]
        d = gap[np.ix_(first, rest)]
        a, b = np.unravel_index(np.argmin(d), d.shape)
        link[first[a]].add(rest[b])
        link[rest[b]].add(first[a])

    def mean(g):
        w = size[member[g]]
        return (colour[member[g]] * w[:, None]).sum(0) / w.sum(), w.sum()

    out = {}
    wanted = sorted(set(limits), reverse=True)
    while wanted:
        while wanted and len(member) <= wanted[0]:
            lab = np.full(n, -1)
            for j, g in enumerate(member):
                lab[member[g]] = j
            out[wanted.pop(0)] = lab
        if not wanted or len(member) <= 1:
            break
        stats = {g: mean(g) for g in member}
        costs = []
        for g in member:
            for h in link[g]:
                if g < h:
                    (ca, wa), (cb, wb) = stats[g], stats[h]
                    costs.append((wa * wb / (wa + wb) * float(((ca - cb) ** 2).sum()), g, h))
        low = min(c for c, _, _ in costs)
        root = {}

        def find(x):
            while root.get(x, x) != x:
                x = root[x]
            return x

        for c, g, h in costs:                 # every merge that costs the same as the cheapest, in one step
            if c <= low * (1 + 1e-9) + 1e-12:
                rg, rh = find(g), find(h)
                if rg != rh:
                    root[max(rg, rh)] = min(rg, rh)
        for g in sorted(member):
            r = find(g)
            if r != g:
                member[r] += member.pop(g)
                for q in link.pop(g):
                    link[q].discard(g)
                    if q != r:
                        link[q].add(r)
                        link[r].add(q)
                link[r].discard(r)
    for k in wanted:
        lab = np.full(n, -1)
        for j, g in enumerate(member):
            lab[member[g]] = j
        out[k] = lab
    return {"parts": parts, "size": size, "seen": seen, "levels": out}


def recoloured(res: dict, lab: np.ndarray, path) -> Path:
    """The model with every group in the colour that covers most of it, written the way the renderer wants it."""
    from brickagent import write

    parts, size = res["parts"], res["size"]
    code = [p[1] for p in parts]
    for j in range(lab.max() + 1):
        mine = np.flatnonzero(lab == j)
        share = {}
        for i in mine:
            share[parts[i][1]] = share.get(parts[i][1], 0) + size[i]
        best = max(share, key=share.get)
        for i in mine:
            code[i] = best
    with tempfile.TemporaryDirectory(prefix="budget-parts-") as tmp:
        flat = Path(tmp) / "m.ldr"
        with open(flat, "w") as f:
            f.write("0 simplified\n0 Name: m.ldr\n")
            for (stem, _, R, t), c in zip(parts, code):
                f.write("1 %d %s %s %s.dat\n" % (c, " ".join("%g" % v for v in t), " ".join("%g" % v for v in R.ravel()), stem))
        write(T.load_assembly(flat, "simplified"), path)
    return Path(path)


def main():
    from PIL import Image, ImageDraw

    from blur_gauss import font

    out_dir = T.DATA / "budget_runs" / "guided1" / "parts_merge"
    out_dir.mkdir(exist_ok=True)
    levels = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))
    big, small = font(20), font(15)
    w, h, pad, top = 480, 360, 14, 56
    for name in sys.argv[1:]:
        f = T.facts(name)
        src = T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"
        ks = [int(np.ceil(f["n"] / share)) for share, _ in levels]
        res = groups(src, ks)
        tiles = []
        with tempfile.TemporaryDirectory(prefix="budget-parts-") as tmp:
            pic = Path(tmp) / "o.png"
            outside.node_view(src, pic, outside.VIEWS[0], outside.EL, (w, h), T.LDRAW)
            tiles.append((f"原作\n{f['n']} 个零件，其中看得见的 {int(res['seen'].sum())} 个", Image.open(pic).convert("RGB")))
            for (share, label), k in zip(levels, ks):
                lab = res["levels"][k]
                mpd = recoloured(res, lab, Path(tmp) / f"{k}.mpd")
                pic = Path(tmp) / f"{k}.png"
                p = outside.node_view(mpd, pic, outside.VIEWS[0], outside.EL, (w, h), T.LDRAW)
                if p.returncode:
                    raise RuntimeError(p.stderr[-800:])
                tiles.append((f"{label}（上限 {k}）\n合并成 {lab.max() + 1} 组", Image.open(pic).convert("RGB")))
        sheet = Image.new("RGB", (pad + len(tiles) * (w + pad), top + h + 56), "white")
        d = ImageDraw.Draw(sheet)
        d.text((pad, 14), f"以零件为单位：{f['name']}", fill="black", font=big)
        for i, (label, t) in enumerate(tiles):
            x = pad + i * (w + pad)
            sheet.paste(t, (x, top))
            d.multiline_text((x, top + h + 6), label, fill="black", font=small, spacing=3)
        sheet.save(out_dir / f"{name}.png")
        print(out_dir / f"{name}.png", sheet.size, "| groups", [int(res["levels"][k].max() + 1) for k in ks], flush=True)


if __name__ == "__main__":
    main()
