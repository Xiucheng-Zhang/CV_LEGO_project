"""方案五: after the fixed edge-preserving blur, neighbouring areas are merged, the two most alike first, until N flat
areas are left (hierarchical region merging with Ward's cost: size x colour difference squared). The number of areas
is exact, the result does not depend on a random start, and the areas of a lower level are unions of the areas of
the level above. No model is called.

    ../.venv-brick/bin/python blur_merge.py 6695-1 41616-1 21011-1
"""

import heapq
import sys

import numpy as np
from PIL import Image, ImageDraw

import coarse as C
import look as L
import task as T
from blur_gauss import font, tile
from blur_kinds import bilateral
from blur_schemes import LEVELS, MAIN_VIEW, SHARE

OUT = T.DATA / "budget_runs" / "guided1" / "blur_kinds"


def merge_down(colour, inside, wanted, power=1.0):
    """Labels (h, w) for every number of areas in `wanted`; -1 outside the model."""
    h, w = inside.shape
    ident = -np.ones((h, w), int)
    ys, xs = np.nonzero(inside)
    ident[ys, xs] = np.arange(len(ys))
    total = [colour[y, x] / 255.0 for y, x in zip(ys, xs)]
    count = [1] * len(ys)
    parent = list(range(len(ys)))
    near = [set() for _ in ys]
    for y, x in zip(ys, xs):
        for dy, dx in ((0, 1), (1, 0)):
            if y + dy < h and x + dx < w and inside[y + dy, x + dx]:
                a, b = ident[y, x], ident[y + dy, x + dx]
                near[a].add(b)
                near[b].add(a)
    alive = set(range(len(ys)))

    def cost(a, b):
        d = total[a] / count[a] - total[b] / count[b]
        return (count[a] * count[b] / (count[a] + count[b])) ** power * float(d @ d)

    heap = [(cost(a, b), a, b) for a in alive for b in near[a] if a < b]
    heapq.heapify(heap)
    members = {a: [a] for a in alive}
    out = {}
    wanted = sorted(set(min(k, len(alive)) for k in wanted), reverse=True)

    def snapshot(k):
        lab = -np.ones((h, w), int)
        for j, a in enumerate(alive):
            for p in members[a]:
                lab[ys[p], xs[p]] = j
        out[k] = lab

    while wanted and len(alive) > wanted[-1]:
        while wanted and len(alive) == wanted[0]:
            snapshot(wanted.pop(0))
        if not heap:
            break
        c, a, b = heapq.heappop(heap)
        if a not in alive or b not in alive or abs(c - cost(a, b)) > 1e-12:
            continue
        total.append(total[a] + total[b]); count.append(count[a] + count[b])
        new = len(total) - 1
        near.append((near[a] | near[b]) - {a, b})
        members[new] = members.pop(a) + members.pop(b)
        alive -= {a, b}
        for n in near[new]:
            near[n] -= {a, b}
            near[n].add(new)
            heapq.heappush(heap, (cost(new, n), min(new, n), max(new, n)))
        alive.add(new)
    for k in wanted:
        snapshot(k)
    return out


def merge_sym(colour, inside, k, power=1.0):
    """Labels with at most k areas. A view that is the same left and right is merged on its left half only and the
    result is mirrored, so the two halves can never be treated differently."""
    from blur_schemes import mirrored

    h, w = inside.shape
    if not mirrored(colour, inside):
        k = min(k, int(inside.sum()))
        return merge_down(colour, inside, [k], power)[k], False
    half = (w + 1) // 2
    both = (colour[:, :half] + colour[:, ::-1][:, :half]) / 2
    ins = inside[:, :half] & inside[:, ::-1][:, :half]
    lo = max(1, k // 2)
    snaps = merge_down(both, ins, range(lo, k + 1), power)
    best = None
    for kh in sorted(snaps):
        left = snaps[kh]
        centre = set(np.unique(left[:, half - 1])) - {-1}        # areas on the middle line are one area, not two
        full = -np.ones((h, w), int)
        full[:, :half] = left
        right = left[:, ::-1][:, :w - half] if w % 2 else left[:, ::-1]
        shift = np.where((right >= 0) & ~np.isin(right, list(centre)), right + left.max() + 1, right)
        full[:, half:] = shift[:, -(w - half):] if w % 2 == 0 else shift
        n = len(set(np.unique(full)) - {-1})
        if n <= k:
            best = full
    if best is None:
        best = full
    _, dense = np.unique(best, return_inverse=True)
    dense = dense.reshape(h, w) - (1 if (best < 0).any() else 0)
    return dense, True


def paint(colour, lab):
    out = colour.copy()
    for j in range(lab.max() + 1):
        out[lab == j] = colour[lab == j].mean(0)
    return out


VARIANTS = ((5, 1.0, "方案五：保边模糊后逐步合并到 N 块（合并顺序：面积 × 颜色差）"),
            (6, 0.5, "方案六：同上，但面积的权重减半（小而颜色差别大的东西留得更久）"),
            (7, 0.0, "方案七：同上，完全不看面积，只看颜色差"))


def main():
    big, small = font(20), font(14)
    width, pad, top = 250, 18, 70
    prepared = []
    for name in sys.argv[1:]:
        f = T.facts(name)
        m = L.prepare(C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"))
        cell = np.array([C.P, C.P, C.P])             # 2 LDU per pixel: an eye is about ten pixels wide, not one or two
        fine = L.level(m, cell)
        radius = SHARE * (np.array(fine["alpha"].shape) * cell).max()
        want = MAIN_VIEW.get(name, "front")
        _, cover, colour = next(v for v in L.views(fine["alpha"], fine["rgb"]) if v[0] == want)
        px = (cell[0], cell[1])
        _, soft = bilateral(cover, colour, (radius / px[1], radius / px[0]))
        prepared.append((name, f, cover, colour, soft, px))
        print(name, "view", cover.shape, "blurred", flush=True)
    for number, power, title in VARIANTS:
        rows = []
        for name, f, cover, colour, soft, px in prepared:
            inside = cover > 0.5
            unit = width * 20 / (cover.shape[1] * px[0])
            row = [(f"原作\n{f['n']} 个零件", tile(cover, colour, px, unit)), ("固定的模糊（保边）", tile(cover, soft, px, unit))]
            for share, label in LEVELS:
                k = int(np.ceil(f["n"] / share))
                lab, sym = merge_sym(soft, inside, k, power)
                row.append((f"{label}\n{lab.max() + 1} 块", tile(cover, paint(soft, lab), px, unit)))
            rows.append(row)
            print(number, name, "done", flush=True)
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
        sheet.save(OUT / f"scheme_{number}.png")
        print(OUT / f"scheme_{number}.png", sheet.size, flush=True)


if __name__ == "__main__":
    main()
