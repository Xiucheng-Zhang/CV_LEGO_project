"""The original as N one-colour boxes, merged by what is seen. No model is called.

    ../.venv-brick/bin/python parts_views.py 6695-1 41616-1 21011-1

Unit: the model's own parts, each as its bounding box with its colour.
Step: merge two neighbouring groups into ONE box (the box around both), the cheapest pair first, until at most N boxes
are left (N = the part limit).
Cost of a merge: how much farther the boxes then look from the original, seen from above and from the four sides.
A pixel counts 1 where the outline is wrong (box where the original has nothing, or nothing where it has something)
and (colour difference as the eye sees it: CIELAB distance / 100, black to white = 1) where the colour is wrong.
The merged box takes the colour, of the two, that costs less.
Nothing else enters the cost: what cannot be seen merges for free, and filling a gap that shows costs its area.
Merges that cost the same as the cheapest one are done in the same step, so two things that look alike share one fate.
"""

import sys

import numpy as np

import coarse as C
import look as L
import task as T
from parts_merge import boxes

P = C.P
VIEWS = (("top", 1, 1), ("front", 2, -1), ("back", 2, 1), ("left", 0, -1), ("right", 0, 1))   # name, axis, side of the viewer


def lab(rgb):
    """sRGB in 0..1 -> CIELAB (D65)."""
    rgb = np.asarray(rgb, float)
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    xyz = lin @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T
    f = xyz / np.array([0.95047, 1.0, 1.08883])
    f = np.where(f > 0.008856, np.cbrt(f), 7.787 * f + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def reference(occ, pid, colour) -> list:
    """What the original shows in each view: (covered[h, w], colour known[h, w], colour[h, w, 3]).
    A pixel has the colour of the part it shows (the part's own colour: a print on it is not read)."""
    out = []
    for _, k, s in VIEWS:
        a, p = np.moveaxis(occ, k, 0), np.moveaxis(pid, k, 0)
        if s > 0:
            a, p = a[::-1], p[::-1]
        has = a & (p >= 0)
        first = np.take_along_axis(p, has.argmax(0)[None], 0)[0]
        out.append((a.any(0), has.any(0), colour[np.maximum(first, 0)]))
    return out


def upright(name: str, img):
    """A view as a picture, turned the way look.views turns it."""
    if name == "top":
        return np.swapaxes(img, 0, 1)
    if name in ("front", "back"):
        img = np.swapaxes(img, 0, 1)[::-1]
        return img[:, ::-1] if name == "back" else img
    img = img[::-1]
    return img[:, ::-1] if name == "left" else img


def merge_views(model_file, limits, touch: float = 1.5) -> dict:
    parts = C.read_parts(model_file)
    box = boxes(parts)
    rgbs = C.colour_rgb()
    frame = C.voxels(model_file)
    m = L.prepare(frame)
    fine = L.level(m, np.array([P] * 3))
    n = np.array(fine["alpha"].shape)
    own = np.array([rgbs.get(p[1], (128, 128, 128)) for p in parts], float) / 255.0
    shown = reference(m["occ"], m["pid"], own)
    ref = [(cover, known, lab(colour)) for cover, known, colour in shown]
    seen = np.bincount(m["pid"][m["ext"]], minlength=len(parts)) > 0

    def index(b):
        i0 = np.clip(np.floor((b[0] - frame["lo"]) / P + 0.5).astype(int), 0, n - 1)
        i1 = np.clip(np.floor((b[1] - frame["lo"]) / P + 0.5).astype(int), i0 + 1, n)
        i0[1], i1[1] = n[1] - i1[1], n[1] - i0[1]          # layers from the ground up
        return i0, i1

    def rect(i0, i1, k, s):
        o = [a for a in range(3) if a != k]
        return (slice(i0[o[0]], i1[o[0]]), slice(i0[o[1]], i1[o[1]])), (n[k] - i1[k] if s > 0 else i0[k])

    wrong = {}                                             # (view, colour) -> how wrong a pixel of that colour is

    def error(v, code):
        if (v, code) not in wrong:
            cover, known, colour = ref[v]
            c = lab(np.array(rgbs.get(code, (128, 128, 128)), float) / 255.0)
            wrong[v, code] = np.where(cover, known * np.minimum(1.0, np.sqrt(((colour - c) ** 2).sum(-1)) / 100.0), 1.0)
        return wrong[v, code]

    depth = [np.full(r[0].shape, np.inf) for r in ref]
    owner = [np.full(r[0].shape, -1) for r in ref]
    paint = [np.full(r[0].shape, -1) for r in ref]         # colour code shown
    err = [r[0].astype(float) for r in ref]                # nothing drawn yet: wrong wherever the original is

    def put(key, i0, i1, code, a=-2, b=-2, dry=False):
        """Draw a box; with `a`, `b` it replaces those two groups. Returns the change in what is wrong."""
        total = 0.0
        for v, (_, k, s) in enumerate(VIEWS):
            sl, d = rect(i0, i1, k, s)
            own = owner[v][sl]
            mask = (own == a) | (own == b) | (d < depth[v][sl])
            e = error(v, code)[sl]
            total += float((e - err[v][sl])[mask].sum())
            if not dry:
                depth[v][sl][mask] = d
                owner[v][sl][mask] = key
                paint[v][sl][mask] = code
                err[v][sl][mask] = e[mask]
        return total

    g = {}
    for i in np.flatnonzero(seen):
        i = int(i)
        i0, i1 = index(box[i])
        g[i] = {"parts": [i], "box": box[i].copy(), "i0": i0, "i1": i1, "code": parts[i][1]}
        put(i, i0, i1, parts[i][1])

    def near(p0, p1, q0, q1):
        """Do two boxes share pixels in any view?"""
        hit = (p0 < q1) & (q0 < p1)
        return (hit[0] and hit[1]) or (hit[1] and hit[2]) or (hit[0] and hit[2])

    def price(a, b):
        i0, i1 = np.minimum(g[a]["i0"], g[b]["i0"]), np.maximum(g[a]["i1"], g[b]["i1"])
        best = min((put(a, i0, i1, code, a, b, dry=True), code) for code in dict.fromkeys((g[a]["code"], g[b]["code"])))
        return best[0], best[1], i0, i1

    out, cache, steps = {}, {}, []
    wanted = sorted(set(limits), reverse=True)

    def snapshot(k):
        out[k] = {"boxes": [{"box": v["box"].copy(), "parts": list(v["parts"]), "code": v["code"]} for v in g.values()],
                  "views": [(upright(name, p >= 0), upright(name, p).copy()) for (name, _, _), p in zip(VIEWS, paint)],
                  "wrong": float(sum(e.sum() for e in err) / sum(r[0].sum() for r in ref))}

    while wanted:
        while wanted and len(g) <= wanted[0]:
            snapshot(wanted.pop(0))
        if not wanted or len(g) <= 1:
            break
        keys = np.array(sorted(g))
        lo = np.array([g[a]["box"][0] for a in keys])
        hi = np.array([g[a]["box"][1] for a in keys])
        gap = np.maximum(0, np.maximum(lo[:, None] - hi[None], lo[None] - hi[:, None])).max(-1)
        gap[np.tril_indices(len(keys))] = np.inf
        pairs = np.argwhere(gap <= touch)
        if not len(pairs):                                 # nothing touches any more: the two nearest groups
            pairs = np.array([np.unravel_index(gap.argmin(), gap.shape)])
        costs = []
        for x, y in pairs:
            a, b = int(keys[x]), int(keys[y])
            if (a, b) not in cache:
                cache[a, b] = price(a, b)
            costs.append((cache[a, b][0], a, b))
        costs.sort()
        low, done, gone, now = costs[0][0], [], set(), {}
        for c, a, b in costs:                              # what costs the same as the cheapest is done in the same step
            if c > low + 1e-6 * (1 + abs(low)):
                break
            a, b = sorted((now.get(a, a), now.get(b, b)))
            if a == b:
                continue
            c, code, i0, i1 = price(a, b)                  # priced again: an earlier merge of this step may have changed it
            if c > low + 1e-6 * (1 + abs(low)):
                continue
            put(a, i0, i1, code, a, b)
            steps.append({"left": len(g) - 1, "cost": c, "a": list(g[a]["parts"]), "b": list(g[b]["parts"]), "code": code})
            g[a].update(box=np.array([np.minimum(g[a]["box"][0], g[b]["box"][0]), np.maximum(g[a]["box"][1], g[b]["box"][1])]),
                        i0=i0, i1=i1, code=code, parts=g[a]["parts"] + g[b]["parts"])
            del g[b]
            now.update({k: a for k, v in now.items() if v == b})
            now[b] = a
            gone |= {a, b}
            done.append((i0, i1))
        cache = {k: v for k, v in cache.items()
                 if k[0] not in gone and k[1] not in gone and not any(near(v[2], v[3], q0, q1) for q0, q1 in done)}
    for k in wanted:
        snapshot(k)
    return {"parts": parts, "box": box, "seen": seen, "levels": out, "frame": frame, "fine": fine, "steps": steps,
            "original": [(upright(name, cover), upright(name, colour * 255.0)) for (name, _, _), (cover, _, colour) in zip(VIEWS, shown)]}


def sides(level: dict) -> dict:
    """One level as {view name: (coverage, colour)}, the form blocks3d.write_sides draws."""
    rgbs = C.colour_rgb()
    out = {}
    for (name, _, _), (cover, code) in zip(VIEWS, level["views"]):
        colour = np.zeros(code.shape + (3,))
        for c in np.unique(code[code >= 0]):
            colour[code == c] = rgbs.get(int(c), (128, 128, 128))
        out[name] = (cover.astype(float), colour)
    return out


def main():
    from PIL import Image, ImageDraw

    import parts_boxes as old
    from blur_gauss import font, tile

    out_dir = T.DATA / "budget_runs" / "guided1" / "parts_views"
    out_dir.mkdir(exist_ok=True)
    levels = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))
    view = {"6695-1": "left", "41616-1": "front", "21011-1": "front", "722-1_Helicopter": "front"}
    rgbs = C.colour_rgb()

    def coloured(code):
        img = np.zeros(code.shape + (3,))
        for c in np.unique(code[code >= 0]):
            img[code == c] = rgbs.get(int(c), (128, 128, 128))
        return img

    big, small = font(20), font(15)
    width, pad, top, left = 400, 16, 56, 150
    for name in sys.argv[1:]:
        f = T.facts(name)
        src = T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"
        ks = [int(np.ceil(f["n"] / share)) for share, _ in levels]
        new = merge_views(src, ks)
        was = old.merge_boxes(src, ks)
        v = view.get(name, "front")
        at = [x[0] for x in VIEWS].index(v)
        unit = None

        def scaled(cover, colour):
            return tile(cover.astype(float), colour, (P, P), unit)

        cover, colour = new["original"][at]
        unit = width * 20 / (cover.shape[1] * P)
        original = scaled(cover, colour)
        rows = []
        row = [(original, f"原作\n{f['n']} 个零件")]
        for (share, label), k in zip(levels, ks):
            a, rgb = old.paint(was, was["levels"][k], new["frame"])
            _, cover, colour = next(x for x in L.views(a, rgb) if x[0] == v)
            row.append((scaled(cover, colour), f"{label}（上限 {k}）\n{len(was['levels'][k])} 个方块"))
        rows.append(("旧：按体积算", row))
        row = [(original, "")]
        for (share, label), k in zip(levels, ks):
            cover, code = new["levels"][k]["views"][at]
            row.append((scaled(cover, coloured(code)), f"{label}（上限 {k}）\n{len(new['levels'][k]['boxes'])} 个方块"))
        rows.append(("新：按看得见的算", row))
        hh = max(t.height for _, row in rows for t, _ in row)
        sheet = Image.new("RGB", (left + 4 * (width + pad), top + len(rows) * (hh + 60 + pad)), "white")
        d = ImageDraw.Draw(sheet)
        d.text((pad, 14), f"零件并成 N 个方块：{f['name']}", fill="black", font=big)
        y = top
        for title, row in rows:
            d.text((pad, y + hh // 2 - 8), title, fill="black", font=small)
            for i, (t, label) in enumerate(row):
                sheet.paste(t, (left + i * (width + pad), y + (hh - t.height) // 2))
                d.multiline_text((left + i * (width + pad), y + hh + 6), label, fill="black", font=small, spacing=3)
            y += hh + 60 + pad
        sheet.save(out_dir / f"{name}.png")
        print(out_dir / f"{name}.png", sheet.size, "| new", [(len(new["levels"][k]["boxes"]), round(new["levels"][k]["wrong"], 3)) for k in ks],
              "| old", [len(was["levels"][k]) for k in ks], flush=True)


if __name__ == "__main__":
    main()
