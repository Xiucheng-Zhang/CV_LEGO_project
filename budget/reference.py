"""The reference picture: the original as at most N one-colour boxes, N being the part limit. No model is called.

    ../.venv-brick/bin/python reference.py 6695-1 41616-1 --levels quarter,eighth

writes data/budget_runs/reference/<original>_<level>.png, the picture an agent is given for that original and limit.

How the picture is made:
  1. Every part of the original that can be seen from outside is a box (its bounding box) in its own colour.
  2. One step merges two neighbouring groups of parts into ONE box, the box around both, in one of their two colours.
     The step taken is the cheapest one.
  3. The cost of a step is how much farther the boxes then look from the original, seen from above and from the four
     sides. A pixel counts 1 where the outline is wrong (a box where the original has nothing, or nothing where the
     original has something), and the colour difference as the eye sees it (CIELAB distance / 100, so black against
     white is 1) where the colour is wrong. Of the two colours the merged box takes the one that costs less.
     Nothing else enters the cost: what cannot be seen merges for free, and covering a gap that shows costs its area.
  4. Steps that cost the same as the cheapest one are taken together, so two things that look alike share one fate.
  5. Merging stops when at most N boxes are left. The five views of those boxes are the picture.

The part limit only decides where merging stops. A box is not a part: the picture shows a rough look of the original,
not what N parts can build.
"""

import argparse

import numpy as np
from PIL import Image, ImageDraw

import model as M
from pictures import BACKGROUND

# name, grid axis looked along, side the viewer stands on (+1: the high end of the axis), label in the picture
VIEWS = (("top", 1, 1, "from above"), ("front", 2, -1, "from -z"), ("back", 2, 1, "from +z"),
         ("left", 0, -1, "from -x"), ("right", 0, 1, "from +x"))
TOUCH = 1.5        # LDU: two groups are neighbours when their boxes are at most this far apart
SAME = 1e-6        # two costs count as the same when they differ by less than this (relative)


def lab(rgb):
    """sRGB in 0..1 -> CIELAB (D65)."""
    rgb = np.asarray(rgb, float)
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    xyz = lin @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T
    f = xyz / np.array([0.95047, 1.0, 1.08883])
    f = np.where(f > 0.008856, np.cbrt(f), 7.787 * f + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def code_rgb(code: int) -> tuple:
    return M.colour_table().get(code, (128, 128, 128))


def upright(name: str, image):
    """A view, stored as [first other grid axis, second other grid axis], turned into a picture with up at the top."""
    if name == "top":
        return np.swapaxes(image, 0, 1)
    if name in ("front", "back"):
        image = np.swapaxes(image, 0, 1)[::-1]
        return image[:, ::-1] if name == "back" else image
    image = image[::-1]
    return image[:, ::-1] if name == "left" else image


class Views:
    """What a set of one-colour boxes shows in the five views, and how far that is from the original."""

    def __init__(self, grid: dict):
        self.low = grid["low"]
        self.shape = np.array(grid["filled"].shape)
        colour = M.part_colours(grid["parts"]) / 255.0
        self.original = []                     # per view: covered, colour known, colour (CIELAB)
        self.original_rgb = []                 # per view: colour (0..255), for showing the original
        for _, axis, side, _ in VIEWS:
            filled, part = np.moveaxis(grid["filled"], axis, 0), np.moveaxis(grid["part"], axis, 0)
            if side > 0:
                filled, part = filled[::-1], part[::-1]
            known = filled & (part >= 0)       # the first cell on the line of sight that belongs to a part
            first = np.take_along_axis(part, known.argmax(0)[None], 0)[0]
            rgb = colour[np.maximum(first, 0)]  # the part's own colour: a print on it is not read
            self.original.append((filled.any(0), known.any(0), lab(rgb)))
            self.original_rgb.append(rgb * 255.0)
        self.depth = [np.full(v[0].shape, np.inf) for v in self.original]   # how near the box shown at a pixel is
        self.owner = [np.full(v[0].shape, -1) for v in self.original]       # which group that box belongs to
        self.code = [np.full(v[0].shape, -1) for v in self.original]        # its colour code
        self.wrong = [v[0].astype(float) for v in self.original]            # nothing drawn: wrong wherever the original is
        self._wrong_if = {}

    def cells(self, box) -> tuple:
        """A world box as a range of grid cells (low, high); at least one cell thick."""
        i0 = np.clip(np.floor((box[0] - self.low) / M.PITCH + 0.5).astype(int), 0, self.shape - 1)
        i1 = np.clip(np.floor((box[1] - self.low) / M.PITCH + 0.5).astype(int), i0 + 1, self.shape)
        i0[1], i1[1] = self.shape[1] - i1[1], self.shape[1] - i0[1]          # world y runs down, layers run up
        return i0, i1

    def _wrong_as(self, view: int, code: int):
        """How wrong every pixel of a view would be if it showed this colour."""
        if (view, code) not in self._wrong_if:
            covered, known, colour = self.original[view]
            mine = lab(np.array(code_rgb(code), float) / 255.0)
            apart = np.minimum(1.0, np.sqrt(((colour - mine) ** 2).sum(-1)) / 100.0)
            self._wrong_if[view, code] = np.where(covered, known * apart, 1.0)
        return self._wrong_if[view, code]

    def place(self, group: int, i0, i1, code: int, instead_of: tuple = (), dry: bool = False) -> float:
        """Draw a box for `group`, replacing the groups in `instead_of` (which it encloses). Returns by how much the
        views get farther from the original; with `dry` nothing is drawn."""
        a, b = (*instead_of, -2, -2)[:2]
        change = 0.0
        for v, (_, axis, side, _) in enumerate(VIEWS):
            u, w = [k for k in range(3) if k != axis]
            area = (slice(i0[u], i1[u]), slice(i0[w], i1[w]))
            near = self.shape[axis] - i1[axis] if side > 0 else i0[axis]
            owner = self.owner[v][area]
            shows = (owner == a) | (owner == b) | (near < self.depth[v][area])
            wrong = self._wrong_as(v, code)[area]
            change += float((wrong - self.wrong[v][area])[shows].sum())
            if not dry:
                self.depth[v][area][shows] = near
                self.owner[v][area][shows] = group
                self.code[v][area][shows] = code
                self.wrong[v][area][shows] = wrong[shows]
        return change

    def distance(self) -> float:
        """Wrong pixels as a share of the pixels the original covers, over the five views."""
        return float(sum(w.sum() for w in self.wrong) / sum(v[0].sum() for v in self.original))

    def pictures(self) -> dict:
        """The boxes as drawn now: {view name: (covered, colour 0..255)}, up at the top."""
        out = {}
        for (name, *_), code in zip(VIEWS, self.code):
            rgb = np.zeros(code.shape + (3,))
            for c in np.unique(code[code >= 0]):
                rgb[code == c] = code_rgb(int(c))
            out[name] = (upright(name, (code >= 0).astype(float)), upright(name, rgb))
        return out

    def original_pictures(self) -> dict:
        return {name: (upright(name, v[0].astype(float)), upright(name, rgb))
                for (name, *_), v, rgb in zip(VIEWS, self.original, self.original_rgb)}


def share_pixels(p0, p1, q0, q1) -> bool:
    """Do two ranges of grid cells fall on the same pixels in any view?"""
    hit = (p0 < q1) & (q0 < p1)
    return bool((hit[0] and hit[1]) or (hit[1] and hit[2]) or (hit[0] and hit[2]))


def merge(model_file, limits) -> dict:
    """The original merged down to each of `limits` boxes.

    Returns {"original": views of the original, "levels": {limit: {"boxes", "views", "distance"}}, "steps": the merges
    in order}. A box is {"box": world box, "parts": indices of its parts, "code": colour code}."""
    grid = M.solid(model_file)
    parts = grid["parts"]
    box = M.part_boxes(parts)
    views = Views(grid)
    groups = {}
    for i in map(int, np.flatnonzero(grid["seen"])):
        i0, i1 = views.cells(box[i])
        groups[i] = {"parts": [i], "box": box[i].copy(), "i0": i0, "i1": i1, "code": parts[i][1]}
        views.place(i, i0, i1, parts[i][1])

    def price(a: int, b: int) -> tuple:
        """Cost of merging two groups, the colour the box takes, and its cells."""
        i0, i1 = np.minimum(groups[a]["i0"], groups[b]["i0"]), np.maximum(groups[a]["i1"], groups[b]["i1"])
        cost, code = min((views.place(a, i0, i1, code, (a, b), dry=True), code)
                         for code in dict.fromkeys((groups[a]["code"], groups[b]["code"])))
        return cost, code, i0, i1

    def neighbours() -> list:
        """Pairs of groups whose boxes touch; if none do, the two nearest groups."""
        keys = np.array(sorted(groups))
        lo = np.array([groups[k]["box"][0] for k in keys])
        hi = np.array([groups[k]["box"][1] for k in keys])
        gap = np.maximum(0, np.maximum(lo[:, None] - hi[None], lo[None] - hi[:, None])).max(-1)
        gap[np.tril_indices(len(keys))] = np.inf
        pairs = np.argwhere(gap <= TOUCH)
        if not len(pairs):
            pairs = np.array([np.unravel_index(gap.argmin(), gap.shape)])
        return [(int(keys[x]), int(keys[y])) for x, y in pairs]

    levels, steps, priced = {}, [], {}
    wanted = sorted(set(limits), reverse=True)

    def record(limit: int) -> None:
        levels[limit] = {"boxes": [{"box": g["box"].copy(), "parts": list(g["parts"]), "code": g["code"]} for g in groups.values()],
                         "views": views.pictures(), "distance": views.distance()}

    while wanted:
        while wanted and len(groups) <= wanted[0]:
            record(wanted.pop(0))
        if not wanted or len(groups) <= 1:
            break
        costs = []
        for a, b in neighbours():
            if (a, b) not in priced:
                priced[a, b] = price(a, b)
            costs.append((priced[a, b][0], a, b))
        costs.sort()
        cheapest = costs[0][0]
        bound = cheapest + SAME * (1 + abs(cheapest))
        merged_into, changed, drawn = {}, set(), []
        for cost, a, b in costs:
            if cost > bound:
                break
            a, b = sorted((merged_into.get(a, a), merged_into.get(b, b)))
            if a == b:
                continue
            cost, code, i0, i1 = price(a, b)       # priced again: an earlier merge of this step may have changed it
            if cost > bound:
                continue
            views.place(a, i0, i1, code, (a, b))
            steps.append({"left": len(groups) - 1, "cost": cost, "a": list(groups[a]["parts"]), "b": list(groups[b]["parts"]), "code": code})
            groups[a].update(box=np.array([np.minimum(groups[a]["box"][0], groups[b]["box"][0]),
                                           np.maximum(groups[a]["box"][1], groups[b]["box"][1])]),
                             i0=i0, i1=i1, code=code, parts=groups[a]["parts"] + groups[b]["parts"])
            del groups[b]
            merged_into.update({k: a for k, v in merged_into.items() if v == b})
            merged_into[b] = a
            changed |= {a, b}
            drawn.append((i0, i1))
        # a price stays good as long as neither group changed and no pixel its box falls on was redrawn
        priced = {pair: p for pair, p in priced.items()
                  if pair[0] not in changed and pair[1] not in changed and not any(share_pixels(p[2], p[3], *d) for d in drawn)}
    for limit in wanted:
        record(limit)
    return {"original": views.original_pictures(), "levels": levels, "steps": steps}


def write_picture(views: dict, path) -> None:
    """The five views in one row, each with its name above it: the picture given to the agent."""
    stud = int(round(20 / M.PITCH))            # one stud of background all round, so what is at the very edge shows
    longest = max(max(covered.shape) for covered, _ in views.values()) + 2 * stud
    zoom = max(2, min(5, int(round(520 / longest))))
    tiles = []
    for name, _, _, label in VIEWS:
        covered, colour = views[name]
        image = np.pad(covered[..., None] * colour + (1 - covered[..., None]) * BACKGROUND,
                       ((stud, stud), (stud, stud), (0, 0)), constant_values=np.nan)
        image = np.where(np.isnan(image), BACKGROUND, image)
        tile = Image.fromarray(np.clip(image, 0, 255).astype(np.uint8))
        tiles.append((label, tile.resize((tile.width * zoom, tile.height * zoom), Image.NEAREST)))
    pad = 14
    sheet = Image.new("RGB", (pad + sum(t.width + pad for _, t in tiles), 22 + max(t.height for _, t in tiles) + pad), "white")
    draw = ImageDraw.Draw(sheet)
    x = pad
    for label, tile in tiles:
        draw.text((x, 5), label, fill="black")
        sheet.paste(tile, (x, 22))
        x += tile.width + pad
    sheet.save(path)


def main():
    import task as T

    ap = argparse.ArgumentParser(description="Write the reference pictures of some originals.")
    ap.add_argument("originals", nargs="+")
    ap.add_argument("--levels", default="half,quarter,eighth")
    a = ap.parse_args()
    out = T.DATA / "budget_runs" / "reference"
    out.mkdir(parents=True, exist_ok=True)
    for name in a.originals:
        f = T.facts(name)
        levels = a.levels.split(",")
        got = merge(T.original(name) / "model.mpd", [f["limits"][lv] for lv in levels])
        for lv in levels:
            level = got["levels"][f["limits"][lv]]
            write_picture(level["views"], out / f"{name}_{lv}.png")
            print(f"{out / f'{name}_{lv}.png'}: limit {f['limits'][lv]}, {len(level['boxes'])} boxes, "
                  f"{level['distance']:.3f} of the original's pixels wrong", flush=True)


if __name__ == "__main__":
    main()
