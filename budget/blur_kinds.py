"""Side by side: different ways to reduce the resolution of a model's look (no model is called).

    ../.venv-brick/bin/python blur_kinds.py 41616-1 6695-1 21011-1

For each original and for the 1/4 and 1/8 limits, the five views (top, front, back, left, right):
    original         at twice the LEGO grid's resolution
    plain average    every coarse cell is the mean of what it covers (the standard pre-filtered volume)
    majority         every coarse cell takes the most common colour in it
    contrast-weighted average   the mean again, but a pixel counts more the more its colour differs from the plain
                     mean of its cell (detail-preserving downscaling: with exponent 0 it is the plain average)
    edge-preserving smoothing, then nothing else   not a lower resolution: colours are averaged only with nearby
                     SIMILAR colours (bilateral filter), so flat areas become flat and strong contrasts stay
"""

import sys

import numpy as np
from PIL import Image, ImageDraw

import coarse as C
import look as L
import task as T

OUT = T.DATA / "budget_runs" / "guided1" / "blur_kinds"
GREY = np.array([205.0, 208, 214])


def blocks(shape, by):
    """Index of the coarse cell of every fine pixel (rows counted from the bottom so the ground stays aligned)."""
    h, w = shape
    r = ((h - 1 - np.arange(h)) / by[0]).astype(int)
    c = (np.arange(w) / by[1]).astype(int)
    return r.max() - r, c


def pool(cover, colour, by, how, power=1.0):
    r, c = blocks(cover.shape, by)
    H, W = r.max() + 1, c.max() + 1
    oc, orgb = np.zeros((H, W)), np.zeros((H, W, 3))
    for i in range(H):
        for j in range(W):
            a = cover[np.ix_(r == i, c == j)].ravel()
            x = colour[np.ix_(r == i, c == j)].reshape(-1, 3)
            oc[i, j] = a.mean()
            if a.sum() < 1e-6:
                continue
            mean = (a[:, None] * x).sum(0) / a.sum()
            if how == "average":
                orgb[i, j] = mean
            elif how == "majority":
                q = np.round(x / 24).astype(int)
                keys, inv = np.unique(q, axis=0, return_inverse=True)
                best = np.argmax(np.bincount(inv.ravel(), weights=a))
                orgb[i, j] = (a[inv.ravel() == best, None] * x[inv.ravel() == best]).sum(0) / a[inv.ravel() == best].sum()
            else:  # contrast-weighted
                wgt = a * ((np.linalg.norm(x - mean, axis=1) / 441.7) ** power + 1e-3)
                orgb[i, j] = (wgt[:, None] * x).sum(0) / wgt.sum()
    return oc, orgb


def bilateral(cover, colour, sigma_s, sigma_r=0.12, rounds=3):
    """Average each pixel with nearby pixels of similar colour only (sigma_s in pixels as (rows, cols))."""
    out = colour.copy()
    h, w = cover.shape
    ry, rx = int(np.ceil(2 * sigma_s[0])), int(np.ceil(2 * sigma_s[1]))
    for _ in range(rounds):
        new = np.zeros_like(out)
        for y in range(h):
            for x in range(w):
                y0, y1, x0, x1 = max(0, y - ry), min(h, y + ry + 1), max(0, x - rx), min(w, x + rx + 1)
                yy, xx = np.mgrid[y0:y1, x0:x1]
                ws = np.exp(-((yy - y) / sigma_s[0]) ** 2 / 2 - ((xx - x) / sigma_s[1]) ** 2 / 2)
                wr = np.exp(-(np.linalg.norm(out[y0:y1, x0:x1] - out[y, x], axis=-1) / 441.7 / sigma_r) ** 2 / 2)
                wt = ws * wr * cover[y0:y1, x0:x1]
                new[y, x] = (wt[..., None] * out[y0:y1, x0:x1]).sum((0, 1)) / max(1e-9, wt.sum()) if cover[y, x] > 0.05 else out[y, x]
        out = new
    return cover, out


def tile(cover, colour, px, unit):
    img = cover[..., None] * colour + (1 - cover[..., None]) * GREY
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(
        (max(1, int(round(img.shape[1] * px[0] * unit / 20))), max(1, int(round(img.shape[0] * px[1] * unit / 20)))), Image.NEAREST)


def main():
    for name in sys.argv[1:]:
        f = T.facts(name)
        m = L.prepare(C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"))
        cell = C.CELL / 2
        fine = L.level(m, cell)
        vs = L.views(fine["alpha"], fine["rgb"])
        rows = [("original", [(c, rgb, (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1])) for n, c, rgb in vs])]
        for lv, label in (("quarter", "1/4"), ("eighth", "1/8")):
            s = C.scale_for(f["n"], f["limits"][lv])
            for how, text in (("average", "plain average"), ("majority", "majority colour"), ("contrast", "contrast-weighted average")):
                row = []
                for n, c, rgb in vs:
                    px = (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1])
                    oc, orgb = pool(c, rgb, (2 * s, 2 * s), how)
                    row.append((oc, orgb, (px[0] * 2 * s, px[1] * 2 * s)))
                rows.append((f"{label}: {text}", row))
            row = []
            for n, c, rgb in vs:
                px = (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1])
                bc, brgb = bilateral(c, rgb, (s, s))
                row.append((bc, brgb, px))
            rows.append((f"{label}: edge-preserving smoothing", row))
        unit, left = 6.0, 230
        imgs = [(label, [tile(c, rgb, px, unit) for c, rgb, px in row]) for label, row in rows]
        W = left + max(sum(t.width + 12 for t in ts) for _, ts in imgs)
        H = 22 + sum(max(t.height for t in ts) + 12 for _, ts in imgs)
        sheet = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(sheet)
        d.text((left, 4), "top / front / back / left / right", fill="black")
        y = 22
        for label, ts in imgs:
            d.text((6, y + 4), label, fill="black")
            x = left
            for t in ts:
                sheet.paste(t, (x, y))
                x += t.width + 12
            y += max(t.height for t in ts) + 12
        sheet.save(OUT / f"{name}.png")
        print(OUT / f"{name}.png", sheet.size)


if __name__ == "__main__":
    main()
