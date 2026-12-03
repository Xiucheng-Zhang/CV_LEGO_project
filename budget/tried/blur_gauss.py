"""Gaussian blur of a model's look at full resolution (no big blocks), at a strength set by the part limit; and how
many light/dark spots are left at each strength. No model is called.

    ../.venv-brick/bin/python blur_gauss.py 41616-1 6695-1 21011-1
"""

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

import coarse as C
import look as L
import task as T

OUT = T.DATA / "budget_runs" / "guided1" / "blur_kinds"
GREY = np.array([205.0, 208, 214])
BASE = 8.0   # LDU: blur radius (sigma) when nothing is removed; it grows with the square root of n / N


def font(size=14):
    for f in ("/System/Library/Fonts/PingFang.ttc", "/System/Library/Fonts/STHeiti Medium.ttc", "/System/Library/Fonts/Hiragino Sans GB.ttc",
              "/Library/Fonts/Arial Unicode.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default()


def blur(cover, colour, sigma_px):
    a = ndimage.gaussian_filter(cover, sigma_px, mode="constant")
    c = np.stack([ndimage.gaussian_filter(cover * colour[..., k], sigma_px, mode="constant") for k in range(3)], -1)
    return a, c / np.maximum(a, 1e-6)[..., None]


def spots(cover, colour, sigma_px, least=0.03):
    """Light or dark spots still there: local extrema of brightness that differ from their wider surroundings."""
    lum = colour.mean(-1) / 255.0
    lum = np.where(cover > 0.3, lum, np.nan)
    fill = np.where(np.isnan(lum), np.nanmean(lum), lum)
    band = fill - ndimage.gaussian_filter(fill, [2.5 * v for v in sigma_px])
    size = [max(3, int(2 * round(v) + 1)) for v in sigma_px]
    hi = (band == ndimage.maximum_filter(band, size=size)) & (band > least) & (cover > 0.3)
    lo = (band == ndimage.minimum_filter(band, size=size)) & (band < -least) & (cover > 0.3)
    return int(hi.sum() + lo.sum())


def tile(cover, colour, px, unit):
    img = cover[..., None] * colour + (1 - cover[..., None]) * GREY
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(
        (max(1, int(round(img.shape[1] * px[0] * unit / 20))), max(1, int(round(img.shape[0] * px[1] * unit / 20)))), Image.BILINEAR)


def main():
    ft = font()
    for name in sys.argv[1:]:
        f = T.facts(name)
        m = L.prepare(C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"))
        cell = C.CELL / 4                                   # 5 x 2 x 5 LDU: fine enough that the blur, not the grid, sets the detail
        fine = L.level(m, cell)
        vs = [(n, c, rgb, (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1]))
              for n, c, rgb in L.views(fine["alpha"], fine["rgb"])]
        rows = [(f"原作（{f['n']} 个零件）", [(c, rgb, px) for _, c, rgb, px in vs])]
        for share, label in ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"), (16, "十六分之一")):
            sigma = BASE * np.sqrt(share)
            row, count = [], 0
            for _, c, rgb, px in vs:
                sp = (sigma / px[1], sigma / px[0])
                a, col = blur(c, rgb, sp)
                row.append((a, col, px))
                count += spots(a, col, sp)
            rows.append((f"{label}：模糊半径 {sigma:.0f}（{sigma / 20:.1f} 颗凸点宽）\n剩下的明暗斑点 {count} 个；零件上限 {int(np.ceil(f['n'] / share))}", row))
        unit, left = 5.0, 300
        imgs = [(label, [tile(c, rgb, px, unit) for c, rgb, px in row]) for label, row in rows]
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
        sheet.save(OUT / f"{name}_gauss.png")
        print(OUT / f"{name}_gauss.png", sheet.size, [lab.split("\n")[-1] for lab, _ in rows[1:]])


if __name__ == "__main__":
    main()
