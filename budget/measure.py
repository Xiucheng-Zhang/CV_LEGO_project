"""Measures on finished designs that call no model.

    outline_overlap    how much a design's outline overlaps the original's, in the four standard views.
                       It knows nothing of colour and is unreliable for thin shapes: a hint, not a judgement of likeness.
    size               how large a design is relative to its original.
    size_from_parts    the size a design with N parts is expected to have, from the original's part list alone.

    ../.venv-brick/bin/python measure.py sizes pilot1      size of every design of a set of runs, and the expected size
    ../.venv-brick/bin/python measure.py repeats base_1,base_2 ref_1,ref_2
                                                           two conditions, each run more than once on the same items:
                                                           how far apart are two runs of one condition, and how far
                                                           apart are the two conditions
"""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

import model as M
import outside
import task as T

RUNS = T.DATA / "budget_runs"


def outlines(model_file: Path, cache: Path) -> list:
    """The model's outline in the four standard views of BrickAgent's renderer, each cropped to the model and drawn
    on 96 x 96. The renders are kept in `cache`."""
    out = []
    cache.mkdir(parents=True, exist_ok=True)
    for k, az in enumerate(outside.VIEWS):
        png = cache / f"outline_{k}.png"
        if not png.exists():
            p = outside.node_view(model_file, png, az, outside.EL, (480, 360), T.LDRAW)
            if p.returncode:
                raise RuntimeError(p.stderr[-500:])
        shape = np.array(Image.open(png).convert("RGB")).astype(int).sum(-1) > 40   # the renderer's background is pure black
        ys, xs = np.nonzero(shape)
        crop = Image.fromarray((shape[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
        side = max(crop.size)
        square = Image.new("L", (side, side), 0)
        square.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
        out.append(np.array(square.resize((96, 96), Image.BILINEAR)) > 127)
    return out


def outline_overlap(a: list, b: list) -> float:
    """Intersection over union of two sets of outlines, averaged over the views; the best of four quarter turns."""
    best = 0.0
    for turn in range(4):
        v = np.mean([(a[k] & b[(k + turn) % 4]).sum() / max(1, (a[k] | b[(k + turn) % 4]).sum()) for k in range(4)])
        best = max(best, float(v))
    return best


def extent(model_file: Path) -> np.ndarray:
    """The three sides of the model's bounding box."""
    box = M.part_boxes(M.read_parts(model_file))
    return box[:, 1].max(0) - box[:, 0].min(0)


def size(design: Path, original: Path) -> float:
    """Size of a design relative to its original: the cube root of the ratio of their bounding-box volumes."""
    return float((np.prod(extent(design)) / np.prod(extent(original))) ** (1 / 3))


def size_from_parts(original: Path, limit: int) -> float:
    """Expected size of a design with `limit` parts: the share of all parts' volume that the `limit` largest parts
    of the original make up, to the power 1/3. No number is set by hand."""
    box = M.part_boxes(M.read_parts(original))
    volume = np.sort(np.prod(box[:, 1] - box[:, 0], axis=1))[::-1]
    return float((volume[:limit].sum() / volume.sum()) ** (1 / 3))


def sizes(tag: str) -> None:
    levels = [lv for lv, _ in T.LEVELS]
    seen, expected = {lv: [] for lv in levels}, {lv: [] for lv in levels}
    print(f"{'original':20s}" + "".join(f"{lv:>20s}" for lv in levels) + "     (size of the design / expected from the parts)")
    for d in sorted(x for x in (RUNS / tag).iterdir() if (x / "facts.json").exists()):
        f = json.load(open(d / "facts.json"))
        original = d / "original" / "model.mpd"
        row = []
        for lv in levels:
            design = d / lv / "judge" / "model.ldr"
            if not design.exists():
                row.append(f"{'-':>20s}")
                continue
            s, e = size(design, original), size_from_parts(original, f["limits"][lv])
            seen[lv].append(s)
            expected[lv].append(e)
            row.append(f"{s:>13.2f} / {e:.2f}")
        print(f"{d.name:20s}" + "".join(row))
    done = [lv for lv in levels if seen[lv]]
    print(f"{'median':20s}" + "".join(f"{np.median(seen[lv]):>13.2f} / {np.median(expected[lv]):.2f}" if lv in done else f"{'-':>20s}" for lv in levels))
    s = np.concatenate([seen[lv] for lv in done])
    e = np.concatenate([expected[lv] for lv in done])
    share = np.concatenate([[dict(T.LEVELS)[lv] ** (1 / 3)] * len(seen[lv]) for lv in done])
    print(f"mean difference from the size seen, over {len(s)} designs: expected from the parts {np.abs(e - s).mean():.3f}, "
          f"cube root of the share of parts {np.abs(share - s).mean():.3f}, no shrinking {np.abs(1 - s).mean():.3f}")


def repeats(first: list, second: list) -> dict:
    """Two conditions (lists of tags), each run several times on the same items. For every level, on the items all
    runs have: the outline overlap with the original of each condition, the gap between two runs of one condition,
    the difference between the conditions, and how alike two designs of one item are within and across conditions."""
    tags = first + second
    table = {}
    for lv, _ in T.LEVELS:
        rows = []
        for d in sorted(x for x in (RUNS / tags[0]).iterdir() if (x / "facts.json").exists()):
            runs = [RUNS / tag / d.name / lv / "judge" for tag in tags]
            if not all((r / "ws" / "model.mpd").exists() for r in runs):
                continue
            original = outlines(d / "original" / "model.mpd", d / "original" / "outline")
            shapes = [outlines(r / "ws" / "model.mpd", r / "outline") for r in runs]
            to_original = [outline_overlap(original, s) for s in shapes]
            a, b = range(len(first)), range(len(first), len(tags))
            pairs = lambda xs, ys: [outline_overlap(shapes[i], shapes[j]) for i in xs for j in ys if i < j or xs is not ys]  # noqa: E731
            rows.append({"item": d.name, "first": float(np.mean([to_original[i] for i in a])),
                         "second": float(np.mean([to_original[i] for i in b])),
                         "gap": float(np.mean([abs(to_original[i] - to_original[j]) for g in (a, b) for i in g for j in g if i < j])),
                         "alike_within": float(np.mean(pairs(a, a) + pairs(b, b))), "alike_across": float(np.mean(pairs(a, b)))})
        if rows:
            table[lv] = rows
    print(f"{'level':15s} {'items':>5s} {'first':>7s} {'second':>7s} {'second-first':>13s} {'t':>6s} {'better/worse':>13s} "
          f"{'gap of two runs':>16s} {'alike within':>13s} {'alike across':>13s}")
    for lv, rows in table.items():
        diff = np.array([r["second"] - r["first"] for r in rows])
        t = diff.mean() / (diff.std(ddof=1) / np.sqrt(len(diff))) if len(diff) > 1 else float("nan")
        print(f"{lv:15s} {len(rows):5d} {np.mean([r['first'] for r in rows]):7.3f} {np.mean([r['second'] for r in rows]):7.3f} "
              f"{diff.mean():+13.3f} {t:+6.2f} {f'{int((diff > 0).sum())}/{int((diff < 0).sum())}':>13s} "
              f"{np.mean([r['gap'] for r in rows]):16.3f} {np.mean([r['alike_within'] for r in rows]):13.3f} "
              f"{np.mean([r['alike_across'] for r in rows]):13.3f}")
    return table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("sizes", "repeats"))
    ap.add_argument("tags", nargs="+", help="sizes: one tag; repeats: two comma-separated lists of tags")
    a = ap.parse_args()
    if a.what == "sizes":
        sizes(a.tags[0])
    else:
        first, second = (x.split(",") for x in a.tags[:2])
        table = repeats(first, second)
        out = RUNS / second[-1] / f"repeats_vs_{first[0]}.json"
        json.dump(table, open(out, "w"), indent=1)
        print(out)


if __name__ == "__main__":
    main()
