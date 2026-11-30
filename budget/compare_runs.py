"""Compare two sets of runs on the same originals and limits (e.g. the plain agent and the agent with the target).

    ../.venv-brick/bin/python compare_runs.py pilot1 guided1 [--levels half,quarter,eighth]

For every design of both sets, two measures of likeness to the original, neither of which calls a model:
    grid    agreement on the coarse grid matched to the limit (coarse.score: shape, and shape + colour).
            This is the quantity the guided agent was told to raise, so it is not an independent test.
    outline overlap of the outlines in four pictures from BrickAgent's renderer (each model framed to fill the
            picture, best of four quarter turns). It does not use the grid, the scale rule or the colours.
Writes data/budget_runs/<second>/vs_<first>.json and one picture per original in data/budget_runs/<second>/vs_<first>/.
"""

import argparse
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import coarse as C
import outside
import task as T

RUNS = T.DATA / "budget_runs"
NAMES = {"three_quarters": "3/4", "half": "1/2", "quarter": "1/4", "eighth": "1/8"}


def outlines(model: Path, cache: Path) -> list:
    """The model's outline in the four standard views, each cropped to the model and drawn on 96 x 96."""
    out = []
    cache.mkdir(parents=True, exist_ok=True)
    for k, az in enumerate(outside.VIEWS):
        png = cache / f"outline_{k}.png"
        if not png.exists():
            p = outside.node_view(model, png, az, outside.EL, (480, 360), T.LDRAW)
            if p.returncode:
                raise RuntimeError(p.stderr[-500:])
        a = np.array(Image.open(png).convert("RGB")).astype(int).sum(-1) > 40  # the renderer's background is pure black
        ys, xs = np.nonzero(a)
        crop = Image.fromarray((a[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
        side = max(crop.size)
        sq = Image.new("L", (side, side), 0)
        sq.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
        out.append(np.array(sq.resize((96, 96), Image.BILINEAR)) > 127)
    return out


def outline_overlap(a: list, b: list) -> float:
    best = 0.0
    for shift in range(4):
        v = np.mean([(a[k] & b[(k + shift) % 4]).sum() / max(1, (a[k] | b[(k + shift) % 4]).sum()) for k in range(4)])
        best = max(best, float(v))
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("first")
    ap.add_argument("second")
    ap.add_argument("--levels", default="half,quarter,eighth")
    a = ap.parse_args()
    levels = a.levels.split(",")
    out_dir = RUNS / a.second / f"vs_{a.first}"
    out_dir.mkdir(parents=True, exist_ok=True)
    table = {}
    for d in sorted(x for x in (RUNS / a.second).iterdir() if (x / "facts.json").exists()):
        f = T.facts(d.name)
        vox = C.voxels(d / "original" / "model.mpd")
        ref = outlines(d / "original" / "model.mpd", d / "original" / "outline")
        strip = [("original %d" % f["n"], RUNS / a.first / d.name / "renders" / "original" / "final")]
        for lv in levels:
            tg = C.target(vox, C.scale_for(f["n"], f["limits"][lv]))
            for tag in (a.first, a.second):
                r = RUNS / tag / d.name / lv
                if not (r / "result.json").exists():
                    continue
                res = json.load(open(r / "result.json"))
                row = {"valid": bool(res["judge"].get("ok")), "pieces": res["judge"].get("pieces"), "limit": res["limit"]}
                ag = res.get("agent") or {}
                row.update(seconds=ag.get("seconds"), validates=ag.get("validates"), renders=ag.get("renders"),
                           compares=ag.get("compares"), compare_scores=ag.get("compare_scores"),
                           output_tokens=(ag.get("usage") or {}).get("output_tokens"))
                if (r / "judge" / "model.ldr").exists():
                    sc = C.score(C.voxels(r / "judge" / "model.ldr"), tg)
                    row.update(grid_shape=round(sc["shape"], 3), grid_both=round(sc["both"], 3))
                    row["outline"] = round(outline_overlap(ref, outlines(r / "judge" / "ws" / "model.mpd", r / "judge" / "outline")), 3)
                table.setdefault(d.name, {}).setdefault(lv, {})[tag] = row
                label = "%s %s  grid %.2f  outline %.2f%s" % (NAMES.get(lv, lv), "plain" if tag == a.first else "with target",
                                                            row.get("grid_both", 0), row.get("outline", 0), "" if row["valid"] else "  NOT VALID")
                strip.append((label, r / "renders" / "final"))
        W, H = 330, 248
        sheet = Image.new("RGB", (W * len(strip), H * 2 + 20), "white")
        dr = ImageDraw.Draw(sheet)
        for c, (label, folder) in enumerate(strip):
            dr.text((c * W + 5, 4), label, fill="black")
            for rr, v in enumerate((0, 2)):
                if (folder / f"view_{v}.png").exists():
                    sheet.paste(Image.open(folder / f"view_{v}.png").convert("RGB").resize((W, H)), (c * W, 20 + rr * H))
        sheet.save(out_dir / f"{d.name}.png")
    json.dump(table, open(RUNS / a.second / f"vs_{a.first}.json", "w"), indent=1)
    print(f"{'original':18s} level   {'grid shape+colour':>22s}   {'grid shape':>16s}   {'outline':>16s}   valid   seconds")
    agg = {}
    for name, per in table.items():
        for lv in levels:
            x, y = per.get(lv, {}).get(a.first), per.get(lv, {}).get(a.second)
            if not x or not y:
                continue
            for k in ("grid_both", "grid_shape", "outline"):
                agg.setdefault((lv, k), []).append((x.get(k, 0), y.get(k, 0)))
            print(f"{name:18s} {NAMES.get(lv, lv):5s}   {x.get('grid_both', 0):.2f} -> {y.get('grid_both', 0):.2f}          "
                  f"{x.get('grid_shape', 0):.2f} -> {y.get('grid_shape', 0):.2f}       {x.get('outline', 0):.2f} -> {y.get('outline', 0):.2f}"
                  f"      {'yes' if x['valid'] else 'NO'}/{'yes' if y['valid'] else 'NO'}   {x['seconds']} -> {y['seconds']}")
    for lv in levels:
        if (lv, "outline") in agg:
            print(NAMES.get(lv, lv), "mean:", "  ".join("%s %.2f -> %.2f" % (k, np.mean([p[0] for p in agg[lv, k]]), np.mean([p[1] for p in agg[lv, k]]))
                                                     for k in ("grid_both", "grid_shape", "outline")),
                  "| outline better in %d of %d" % (sum(p[1] > p[0] for p in agg[lv, "outline"]), len(agg[lv, "outline"])))


if __name__ == "__main__":
    main()
