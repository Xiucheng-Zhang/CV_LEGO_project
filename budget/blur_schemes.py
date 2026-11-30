"""One fixed blur, then the blurred look cut into as many one-colour blocks as the part limit: four ways, side by side.
No model is called.

    ../.venv-brick/bin/python blur_schemes.py 6695-1 41616-1 21011-1

The blur never changes with the limit: Gaussian, radius = SHARE of the model's longest side.
    方案一  each flat view: Gaussian blur, then the picture is cut into K blocks (k-means on position + colour)
    方案二  each flat view: edge-preserving blur (bilateral) instead, then the same cut
    方案三  in 3D: colours blurred, the solid is cut into K groups, every group drawn as one box (its bounding box)
    方案四  in 3D: the same K groups, but every group keeps its own shape and only gets one colour
K = the part limit of the level.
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
from blur_kinds import bilateral

OUT = T.DATA / "budget_runs" / "guided1" / "blur_kinds"
SHARE = 0.03
LEVELS = ((2, "二分之一"), (4, "四分之一"), (8, "八分之一"))


def mirrored(colour, inside) -> bool:
    """Is this view the same on its left and right halves (same outline, nearly the same colours)?"""
    flip = inside[:, ::-1]
    both = inside & flip
    if both.sum() / max(1, (inside | flip).sum()) < 0.9:
        return False
    return float(np.abs(colour - colour[:, ::-1])[both].mean()) < 20


def cut_picture(colour, inside, px, k, space=1.2, seed=0):
    """Cut the part of a picture that shows the model (`inside`) into about k blocks of nearby pixels of similar
    colour; every block gets its mean colour. The background is never part of a block.
    A view that is the same left and right is cut the same left and right: pixels are grouped by their distance from
    the middle line, so whatever happens to one eye happens to the other."""
    h, w = inside.shape
    yy, xx = np.nonzero(inside)
    size = max(h * px[1], w * px[0])
    sym = mirrored(colour, inside)
    across = np.abs(xx - (w - 1) / 2) if sym else xx.astype(float)
    feat = np.hstack([np.stack([yy * px[1] / size * space, across * px[0] / size * space], 1), colour[yy, xx] / 255.0])

    def run(groups):
        _, lab = kmeans2(feat, max(1, min(groups, len(feat))), minit="++", seed=seed, iter=30)
        image = np.zeros((h, w), int)
        image[yy, xx] = lab + 1
        pieces = sum(ndimage.label(image == j + 1, structure=np.ones((3, 3)))[1] for j in np.unique(lab))
        return lab, pieces

    # a group that does not touch the middle line shows up twice, once on each side: ask for fewer groups then
    lab, pieces = run(k if not sym else max(2, int(round(0.6 * k))))
    out = colour.copy()
    for j in np.unique(lab):
        out[yy[lab == j], xx[lab == j]] = colour[yy[lab == j], xx[lab == j]].mean(0)
    return out, pieces


def flat_views(fine, cell, radius, k, how):
    """方案一 / 方案二: blur the colours of every view, then cut the model's area into k blocks.
    Only colours are blurred, and only with other colours of the model: the outline stays where it is and the
    background never mixes in."""
    row, used = [], []
    for name, cover, colour in L.views(fine["alpha"], fine["rgb"]):
        px = (cell[0], cell[2]) if name == "top" else (cell[0], cell[1]) if name in ("front", "back") else (cell[2], cell[1])
        sig = (radius / px[1], radius / px[0])
        if how == "gauss":
            den = ndimage.gaussian_filter(cover, sig, mode="constant")
            c = np.stack([ndimage.gaussian_filter(cover * colour[..., ch], sig, mode="constant") for ch in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
        else:
            _, c = bilateral(cover, colour, sig)
        if k is not None:
            c, n = cut_picture(c, cover > 0.5, px, k)
            used.append(n)
        row.append((cover, c, px))
    return row, (int(np.mean(used)) if used else 0)


def solid_groups(fine, cell, radius, k, space=3.0, seed=0):
    """方案三 / 方案四: the solid cells in k groups by position and blurred colour."""
    solid = fine["alpha"] > 0.3
    sig = [radius / c for c in cell]
    w = fine["cnt"]
    den = ndimage.gaussian_filter(w, sig, mode="constant")
    soft = np.stack([ndimage.gaussian_filter(w * fine["rgb"][..., ch], sig, mode="constant") for ch in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
    near = ndimage.distance_transform_edt(den < 1e-3, return_indices=True)[1]
    soft = soft[near[0], near[1], near[2]]             # cells with no surface nearby take the nearest colour
    at = np.argwhere(solid)
    size = (np.array(solid.shape) * cell).max()
    feat = np.hstack([at * cell / size * space, soft[tuple(at.T)] / 255.0])
    _, lab = kmeans2(feat, min(k, len(at)), minit="++", seed=seed, iter=30)
    return solid, soft, at, lab


def boxes(fine, cell, radius, k):
    solid, soft, at, lab = solid_groups(fine, cell, radius, k)
    alpha, rgb = np.zeros(solid.shape), np.zeros(solid.shape + (3,))
    groups = sorted(np.unique(lab), key=lambda j: -(lab == j).sum())
    for j in groups:                                  # large boxes first, small ones on top of them
        cells = at[lab == j]
        lo, hi = cells.min(0), cells.max(0) + 1
        alpha[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]] = 1
        rgb[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]] = soft[tuple(cells.T)].mean(0)
    return alpha, rgb, len(groups)


def own_shape(fine, cell, radius, k):
    solid, soft, at, lab = solid_groups(fine, cell, radius, k)
    rgb = np.zeros(solid.shape + (3,))
    for j in np.unique(lab):
        rgb[tuple(at[lab == j].T)] = soft[tuple(at[lab == j].T)].mean(0)
    return fine["alpha"], rgb, len(np.unique(lab))


MAIN_VIEW = {"6695-1": "left", "41616-1": "front", "21011-1": "front"}
SCHEMES = (("方案一", "平面图做高斯模糊，再切成 N 块", "gauss"),
           ("方案二", "平面图做保边模糊，再切成 N 块", "bilateral"),
           ("方案三", "立体：把实体切成 N 组，每组画成一个长方体", "boxes"),
           ("方案四", "立体：切成 N 组，每组保持原形状，只统一颜色", "own"))


def one(row, names, want):
    """The tile of one view out of a row of five."""
    return row[names.index(want)]


def main():
    files = sys.argv[1:]
    big, small = font(20), font(14)
    data = {}
    for name in files:
        f = T.facts(name)
        m = L.prepare(C.voxels(T.DATA / "budget_runs" / "guided1" / name / "original" / "model.mpd"))
        cell = C.CELL / 2
        fine = L.level(m, cell)
        radius = SHARE * (np.array(fine["alpha"].shape) * cell).max()
        px = lambda n: (cell[0], cell[2]) if n == "top" else (cell[0], cell[1]) if n in ("front", "back") else (cell[2], cell[1])
        vox_row = lambda a, rgb: [(c, col, px(n)) for n, c, col in L.views(a, rgb)]
        data[name] = dict(f=f, fine=fine, cell=cell, radius=radius, vox_row=vox_row, want=MAIN_VIEW.get(name, "front"))
    names = list(L.VIEW_NAMES)
    width = 250
    for title, text, how in SCHEMES:
        cells = []
        for name in files:
            d = data[name]
            f, fine, cell, radius, want = d["f"], d["fine"], d["cell"], d["radius"], d["want"]
            row = [(f"原作\n{f['n']} 个零件", one(d["vox_row"](fine["alpha"], fine["rgb"]), names, want))]
            blur_how = "bilateral" if how == "bilateral" else "gauss"
            row.append(("固定的模糊" + ("（保边）" if how == "bilateral" else "（高斯）"), one(flat_views(fine, cell, radius, None, blur_how)[0], names, want)))
            for share, label in LEVELS:
                k = int(np.ceil(f["n"] / share))
                if how in ("gauss", "bilateral"):
                    t = one(flat_views(fine, cell, radius, k, how)[0], names, want)
                elif how == "boxes":
                    a, rgb, k = boxes(fine, cell, radius, k)
                    t = one(d["vox_row"](a, rgb), names, want)
                else:
                    a, rgb, k = own_shape(fine, cell, radius, k)
                    t = one(d["vox_row"](a, rgb), names, want)
                row.append((f"{label}\n{k} 块", t))
            cells.append(row)
        tiles = [[(lab, tile(c, rgb, p, width * 20 / (c.shape[1] * p[0]))) for lab, (c, rgb, p) in row] for row in cells]
        pad, top = 18, 70
        W = pad + 5 * (width + pad)
        H = top + sum(max(t.height for _, t in row) + 52 + pad for row in tiles)
        sheet = Image.new("RGB", (W, H), "white")
        dr = ImageDraw.Draw(sheet)
        dr.text((pad, 14), f"{title}：{text}", fill="black", font=big)
        y = top
        for row in tiles:
            h = max(t.height for _, t in row)
            for i, (lab, t) in enumerate(row):
                x = pad + i * (width + pad)
                sheet.paste(t, (x, y + (h - t.height) // 2))
                dr.multiline_text((x, y + h + 6), lab, fill="black", font=small, spacing=3)
            y += h + 52 + pad
        out = OUT / f"scheme_{SCHEMES.index((title, text, how)) + 1}.png"
        sheet.save(out)
        print(out, sheet.size, flush=True)


if __name__ == "__main__":
    main()
