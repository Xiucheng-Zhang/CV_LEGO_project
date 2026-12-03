"""The original shrunk to the size N parts can build, on the brick grid. No model is called.

Tried on 2026-11-30 and NOT used: the pictures are poor. After shrinking by a factor that is not a whole number the
model's own studs and plates no longer fall on the grid, so even at size 0.93 cells break up (gaps in walls, an eye
lost or doubled). Only step 1, the size, held up; see size_for.

    ../.venv-brick/bin/python shrink.py 6695-1 41616-1 21011-1

  1. Size. Take the N largest parts of the original (N = the part limit). The share of all parts' volume they make up,
     to the power 1/3, is the size of the small version relative to the original. (On the 24 pilot runs this is off by
     0.06 on average; the cube root of N/n is off by 0.14.)
  2. Grid. Shrink the original by that factor and lay it on the brick grid: one cell is one stud wide and one plate
     high. The model is centred, so a mirrored model stays mirrored.
  3. What a cell becomes, with detail kept (after Weber et al. 2016, detail-preserving image downscaling):
     - it is filled if it is fuller than the cells around it are on average (so a thin thing standing free stays,
       and a hole in something solid stays);
     - its colour is the one with the most votes, a vote being a piece of visible surface weighted by how much its
       colour differs from the average colour around it (so one dark dot on a light face stays a dark cell).
     Colours are never mixed: a cell has one of the original's colours.
  `keep=False` is the plain version for comparison: filled if at least half full, colour = most surface.
"""

import sys

import numpy as np
from scipy import ndimage

import coarse as C
import look as L
import task as T
from parts_merge import boxes
from parts_views import lab

P = C.P
STUD, PLATE = 20.0, 8.0


def size_for(box, limit: int) -> float:
    """Size of a version with `limit` parts, relative to the original: from the largest `limit` parts."""
    vol = np.sort(np.prod(box[:, 1] - box[:, 0], axis=1))[::-1]
    return float((vol[:limit].sum() / vol.sum()) ** (1 / 3))


def shrink(model_file, limit: int, keep: bool = True) -> dict:
    parts = C.read_parts(model_file)
    s = size_for(boxes(parts), limit)
    m = L.prepare(C.voxels(model_file))
    occ, pid = m["occ"], m["pid"]
    surf = m["ext"] & (pid >= 0)
    body = occ & (pid >= 0)
    rgbs = C.colour_rgb()
    codes = sorted({p[1] for p in parts})
    rgb_of = np.array([rgbs.get(c, (128, 128, 128)) for c in codes], float)
    lab_of = lab(rgb_of / 255.0)
    ci = np.array([codes.index(p[1]) for p in parts])
    K = len(codes)

    cell = np.array([STUD, PLATE, STUD]) / s               # one brick-grid cell, in the original's own units
    size = np.array(occ.shape) * P
    n = np.maximum(1, np.ceil(size / cell - 1e-6).astype(int))
    off = np.array([(n[0] * cell[0] - size[0]) / 2, 0.0, (n[2] * cell[2] - size[2]) / 2])
    idx = [np.minimum(n[k] - 1, np.floor(((np.arange(occ.shape[k]) + 0.5) * P + off[k]) / cell[k]).astype(int)) for k in range(3)]
    flat = np.ravel_multi_index(np.meshgrid(*idx, indexing="ij"), n)
    cells = int(n.prod())

    full = np.minimum(1.0, np.bincount(flat[occ], minlength=cells) / np.prod(cell / P)).reshape(n)
    seen = np.bincount(flat[surf] * K + ci[pid[surf]], minlength=cells * K).reshape(cells, K).astype(float)
    whole = np.bincount(flat[body] * K + ci[pid[body]], minlength=cells * K).reshape(cells, K).astype(float)

    if keep:
        around = ndimage.uniform_filter(full, 3, mode="constant")
        filled = (full > around + 1e-9) | ((np.abs(full - around) <= 1e-9) & (full >= 0.5))
        total = ndimage.uniform_filter((seen @ lab_of).reshape(tuple(n) + (3,)), (3, 3, 3, 1), mode="constant")
        count = ndimage.uniform_filter(seen.sum(1).reshape(n), 3, mode="constant")
        mean = (total / np.maximum(count, 1e-9)[..., None]).reshape(cells, 3)
        votes = seen * np.sqrt(((lab_of[None] - mean[:, None]) ** 2).sum(-1))
    else:
        filled = full >= 0.5
        votes = seen.copy()
    votes = np.where(votes.max(1, keepdims=True) > 0, votes, seen)       # one colour only: the most surface
    votes = np.where(votes.max(1, keepdims=True) > 0, votes, whole)      # no surface in the cell: what it is made of
    colour = rgb_of[votes.argmax(1)].reshape(tuple(n) + (3,))
    filled &= votes.max(1).reshape(n) > 0
    return {"size": s, "cell": cell, "n": n, "filled": filled, "rgb": colour, "original": m, "parts": len(parts)}


def view_of(alpha, rgb, name: str):
    return next((c, col) for v, c, col in L.views(alpha, rgb) if v == name)


def tile(cover, colour, px, unit: float):
    """A view as a picture: `px` = size of one cell in LDU (across, up), `unit` = pixels per stud."""
    from PIL import Image

    img = cover[..., None] * colour + (1 - cover[..., None]) * np.array([205.0, 208, 214])
    w = max(1, int(round(img.shape[1] * px[0] * unit / STUD)))
    h = max(1, int(round(img.shape[0] * px[1] * unit / STUD)))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((w, h), Image.NEAREST)


def main():
    from PIL import Image, ImageDraw

    from blur_gauss import font
    from parts_views import reference, upright, VIEWS

    out_dir = T.DATA / "budget_runs" / "guided1" / "shrink"
    out_dir.mkdir(exist_ok=True)
    levels = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))
    view = {"6695-1": "left", "41616-1": "front", "21011-1": "front", "722-1_Helicopter": "front", "6912-1": "top", "6886-1": "top"}
    big, small = font(20), font(15)
    width, pad, top, left = 400, 16, 56, 130
    for name in sys.argv[1:]:
        f = T.facts(name)
        src = T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"
        v = view.get(name, "front")
        px = (STUD, STUD) if v == "top" else (STUD, PLATE)
        rows, unit, original = [], None, None
        for title, keep in (("取多数", False), ("保细节", True)):
            row = []
            for share, label in levels:
                k = int(np.ceil(f["n"] / share))
                r = shrink(src, k, keep)
                if original is None:                       # the original, each pixel in the colour of the part it shows
                    m = r["original"]
                    parts = C.read_parts(src)
                    rgbs = C.colour_rgb()
                    own = np.array([rgbs.get(p[1], (128, 128, 128)) for p in parts], float)
                    at = [x[0] for x in VIEWS].index(v)
                    cover, _, colour = reference(m["occ"], m["pid"], own)[at]
                    cover, colour = upright(v, cover).astype(float), upright(v, colour)
                    unit = width * STUD / (cover.shape[1] * P)
                    original = tile(cover, colour, (P, P), unit)
                cover, colour = view_of(r["filled"].astype(float), r["rgb"], v)
                row.append((tile(cover, colour, px, unit), f"{label}（上限 {k}）\n大小 {r['size']:.2f}，{cover.shape[1]} 格宽 {cover.shape[0]} 格高"))
            rows.append((title, [(original, f"原作\n{f['n']} 个零件" if not rows else "")] + row))
        hh = max(t.height for _, row in rows for t, _ in row)
        sheet = Image.new("RGB", (left + 4 * (width + pad), top + len(rows) * (hh + 60 + pad)), "white")
        d = ImageDraw.Draw(sheet)
        d.text((pad, 14), f"缩小到积木格子：{f['name']}", fill="black", font=big)
        y = top
        for title, row in rows:
            d.text((pad, y + hh // 2 - 8), title, fill="black", font=small)
            for i, (t, label) in enumerate(row):
                sheet.paste(t, (left + i * (width + pad), y + (hh - t.height)))
                d.multiline_text((left + i * (width + pad), y + hh + 6), label, fill="black", font=small, spacing=3)
            y += hh + 60 + pad
        sheet.save(out_dir / f"{name}.png")
        print(out_dir / f"{name}.png", sheet.size, flush=True)


if __name__ == "__main__":
    main()
