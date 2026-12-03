"""How the earlier kinds of guidance were put into a workspace and described in the task text. Kept for the record,
exactly as they were in task.py when the runs were made; not used by the current code.

    add_target   'grid':   the coarse grid target with the `compare` command   (runs: guided1)
    add_blocks   'blocks': smoothed colours merged into N colour areas         (runs: blocks1, blocks2)
    add_boxes    'boxes':  N boxes, merged by added volume and colour loss     (runs: boxes1, boxes2)
    add_views    'views':  N boxes, merged by what is seen                     (runs: views1); now reference.py

PROMPT_PARTS is the piece of task.prompt() that chose the extra text; the text each run really got is in its
log/prompt.md.
"""

import os
import stat
from pathlib import Path


def add_target(work: Path, f: dict, level: str) -> dict:
    """Put the original at the level of detail the limit can afford into the workspace (coarse.py), read-only."""
    import numpy as np

    import coarse

    d = work / "target"
    d.mkdir()
    s = coarse.scale_for(f["n"], f["limits"][level])
    tg = coarse.target(coarse.voxels(work / "original" / "model.mpd"), s)
    np.savez(d / "grid.npz", s=s, filled=tg["filled"], colour=tg["colour"], size=np.array(tg["size"]))
    (d / "layers.txt").write_text(coarse.layer_text(tg["filled"], tg["colour"]))
    coarse.picture([("target", tg["filled"], tg["colour"])], d / "views.png", unit=s * 2)
    for p in [*d.iterdir(), d]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))
    return {"kind": "grid", "s": s, "grid": list(tg["filled"].shape)}


def add_blocks(work: Path, f: dict, level: str) -> dict:
    """Put the simplified look of the original for this part limit into the workspace (blocks3d.py), read-only."""
    import blocks3d

    d = work / "target"
    d.mkdir()
    got = blocks3d.write_target(work / "original" / "model.mpd", f["limits"][level], d)
    for p in [*d.iterdir(), d]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))
    return got


def add_boxes(work: Path, f: dict, level: str) -> dict:
    """Put the original as N one-colour boxes (parts_boxes.py) into the workspace as one picture, read-only."""
    import blocks3d
    import coarse
    import parts_boxes

    d = work / "target"
    d.mkdir()
    src = work / "original" / "model.mpd"
    k = f["limits"][level]
    res = parts_boxes.merge_boxes(src, [k])
    alpha, rgb = parts_boxes.paint(res, res["levels"][k], coarse.voxels(src))
    blocks3d.write_views(alpha, rgb, d / "boxes.png")
    for p in [*d.iterdir(), d]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))
    return {"kind": "boxes", "boxes": len(res["levels"][k])}


def add_views(work: Path, f: dict, level: str) -> dict:
    """Put the original as N one-colour boxes, merged by what is seen (parts_views.py), into the workspace as one
    picture, read-only. Same file name and same words in the task text as add_boxes."""
    import blocks3d
    import parts_views

    d = work / "target"
    d.mkdir()
    k = f["limits"][level]
    res = parts_views.merge_views(work / "original" / "model.mpd", [k])
    blocks3d.write_sides(parts_views.sides(res["levels"][k]), d / "boxes.png")
    for p in [*d.iterdir(), d]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))
    return {"kind": "boxes", "boxes": len(res["levels"][k]["boxes"])}


PROMPT_PARTS = r'''
    target_text = compare_text = target_rule = look_text = ""
    if target and target["kind"] == "boxes":
        look_text = """
A rough look of the original is in `target/` (read-only):
- `boxes.png`: the original as coarse one-color boxes, seen from above and from the -z, +z, -x and +x sides.
"""
    elif target and target["kind"] == "blocks":
        look_text = f"""
A simplified look of the original is in `target/` (read-only):
- `blurred.png`: the original with its colors smoothed, seen from above and from the -z, +z, -x and +x sides.
- `blocks.png`: the same views with the surface merged into {target["areas"]} one-color areas.
"""
    elif target:
        gx, gy, gz = target["grid"]
        target_text = f"""## Target
`target/` (read-only) holds the original at the level of detail that {lim} pieces can afford: its shape and colours
averaged over a grid of {gx} by {gz} cells, {gy} layers high. This is the original shrunk by a factor of {target["s"]:g} and
drawn on the LEGO grid, where a cell is one stud wide and one plate high.
- `layers.txt`: the grid layer by layer; every cell gives its colour and how full it is.
- `views.png`: the grid seen from the top, front, back, left and right.

Your model may have any size and face any way: before it is compared it is scaled, turned and moved to fit the grid.

"""
        compare_text = """- `compare` rebuilds the model from `build.py`, draws it on the target's grid and prints how well it agrees with the
  target (0 to 1) and the cells that differ most. It writes `compare.png`: the target's views above yours.
"""
        target_rule = """- Make the model agree with the target as well as you can: of two valid models, the one with the higher `compare`
  agreement is the better one.
"""
'''
