"""A fixed blur of the look, then the best approximation of the blurred look by K flat-colour blocks, K = part limit.
No model is called.

    ../.venv-brick/bin/python blur_blocks.py 41616-1 6695-1 21011-1

Blur: 3D Gaussian of the colour of the outside surface, radius = SHARE of the model's longest side (the same for every
limit). Blocks: k-means on the surface cells, each described by where it is and its blurred colour; every block gets
one colour. More blocks -> smaller things get a block of their own.
"""

import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.cluster.vq import kmeans2

import coarse as C
import look as L
import task as T
from blur_gauss import GREY, font, tile

OUT = T.DATA / "budget_runs" / "guided1" / "blur_kinds"
SHARE = 0.03      # blur radius as a share of the longest side
SPACE = 1.5       # how much position counts against colour when cells are grouped


def blurred(fine, cell):
    size = (np.array(fine["alpha"].shape) * cell).max()
    sig = [SHARE * size / c for c in cell]
    w = fine["cnt"]
    den = ndimage.gaussian_filter(w, sig, mode="constant")
    num = np.stack([ndimage.gaussian_filter(w * fine["rgb"][..., k], sig, mode="constant") for k in range(3)], -1)
    return num / np.maximum(den, 1e-6)[..., None], ndimage.gaussian_filter(fine["alpha"], sig, mode="constant"), SHARE * size


def blocks(shape, cell, colour, k, seed=0):
    """Split the surface of the blurred shape into k groups of nearby cells of similar blurred colour; one colour each."""
    inner = ndimage.binary_erosion(shape, border_value=0)
    at = np.argwhere(shape & ~inner)
    size = (np.array(shape.shape) * cell).max()
    feat = np.hstack([at * cell / size * SPACE, colour[tuple(at.T)] / 255.0])
    centre, lab = kmeans2(feat, k, minit="++", seed=seed, iter=40)
    out = np.zeros_like(colour)
    sizes = []
    for j in range(k):
        mine = lab == j
        if mine.any():
            sizes.append(int(mine.sum()))
            out[tuple(at[mine].T)] = colour[tuple(at[mine].T)].mean(0)
    near = ndimage.distance_transform_edt(~(shape & ~inner), return_indices=True)[1]
    out = out[near[0], near[1], near[2]]          # cells inside take the colour of the nearest surface cell
    return out, len(sizes)


def main():
    ft = font()
    for name in sys.argv[1:]:
        f = T.facts(name)
        m = L.prepare(C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"))
        cell = C.CELL / 2
        fine = L.level(m, cell)
        px = lambda n: (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1])
        soft, soft_alpha, radius = blurred(fine, cell)
        solid = soft_alpha > 0.5                      # the shape after the fixed blur
        rows = [(f"原作（{f['n']} 个零件）", L.views(fine["alpha"], fine["rgb"])),
                (f"固定的模糊\n半径 = 最长边的 {SHARE:.0%}（{radius / 20:.1f} 颗凸点）", L.views(soft_alpha, soft))]
        for share, label in ((2, "二分之一"), (4, "四分之一"), (8, "八分之一")):
            k = int(np.ceil(f["n"] / share))
            col, used = blocks(solid, cell, soft, k)
            rows.append((f"{label}档：把模糊后的样子\n分成 {used} 个色块（上限 {k} 个零件）", L.views(solid.astype(float), col)))
        unit, left = 6.0, 290
        imgs = [(label, [tile(c, rgb, px(n), unit) for n, c, rgb in vs]) for label, vs in rows]
        W = left + max(sum(t.width + 12 for t in ts) for _, ts in imgs)
        H = 26 + sum(max(max(t.height for t in ts), 44) + 14 for _, ts in imgs)
        sheet = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(sheet)
        d.text((left, 4), "上 / 前 / 后 / 左 / 右", fill="black", font=ft)
        y = 26
        for label, ts in imgs:
            d.multiline_text((6, y + 2), label, fill="black", font=ft, spacing=4)
            x = left
            for t in ts:
                sheet.paste(t, (x, y))
                x += t.width + 12
            y += max(max(t.height for t in ts), 44) + 14
        sheet.save(OUT / f"{name}_blocks.png")
        print(OUT / f"{name}_blocks.png", sheet.size)


if __name__ == "__main__":
    main()
