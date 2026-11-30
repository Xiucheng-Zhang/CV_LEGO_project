"""One redesign task: the files an agent is given, and the text it is given.

Run with the BrickAgent environment (../.venv-brick). Used by run_pilot.py; on its own it prints a prompt:
    ../.venv-brick/bin/python task.py 6695-1 quarter

An agent works in a workspace that holds
    original/model.mpd    the original, in BrickAgent's own file form
    original/views.png    four views of it, from BrickAgent's own renderer (the one the agent's `render` uses)
    original/parts.json   its pieces: {part: {colour name: quantity}}  (what BRICKAGENT_SET points to)
    build.py              the one file the agent writes; build() returns the model
The files in original/ are read-only. The agent's commands are in agent_tools/ (validate, render).
"""

import json
import math
import os
import shutil
import stat
import sys
from pathlib import Path

import outside

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DATA = ROOT / "data"
LDRAW = DATA / "ldraw" / "ldraw"
# name -> share of the original's pieces that may be used, from most to fewest
LEVELS = (("full", 1.0), ("three_quarters", 0.75), ("half", 0.5), ("quarter", 0.25), ("eighth", 0.125))

sys.path.insert(0, str(ROOT))

TEMPLATE = '''from brickagent import Assembly


def build():
    model = Assembly("model")
    return model
'''


def limit(n: int, level: str) -> int:
    return math.ceil(n * dict(LEVELS)[level])


def facts(file: str) -> dict:
    info = json.load(open(DATA / "originals" / file / "final.json"))
    return {"file": file, "name": info["name"], "kind": info["kind"], "n": info["n"],
            "limits": {lv: limit(info["n"], lv) for lv, _ in LEVELS}}


def load_assembly(ldr: Path, name: str = "original"):
    """An LDraw file of single parts as a BrickAgent Assembly (every part placed with `add`)."""
    import check_originals as C
    from bricknet.data import load_catalog
    from bricknet.graph import parse_ldr
    from brickagent import Assembly, Pose

    lines = [C.unmirror(t)[0] for t in C.read_lines(ldr)]
    g = parse_ldr("\n".join(" ".join(t) for t in lines))
    stems = load_catalog().id_to_stem
    model = Assembly(name)
    for pid, colour, m in zip(g.part_ids, g.colors, g.transforms):
        model.add(stems[pid], pose=Pose(tuple(m[:3, :3].ravel()), tuple(m[:3, 3])), color=colour)
    return model


def remove(path: Path) -> None:
    """rmtree that also removes the read-only original/ of a workspace."""
    def retry(func, p, _exc):
        os.chmod(os.path.dirname(p), stat.S_IRWXU)
        os.chmod(p, stat.S_IRWXU)
        func(p)

    if Path(path).exists():
        shutil.rmtree(path, onerror=retry)


def make_original(file: str, dest: Path) -> None:
    """The original as every workspace of it gets it. Rendered outside any sandbox, so with the graphics card."""
    from brickagent import write

    src = DATA / "originals" / file
    info = json.load(open(src / "final.json"))
    dest.mkdir(parents=True, exist_ok=True)
    write(load_assembly(src / "final.ldr"), dest / "model.mpd", title=info["name"])
    json.dump(info["set"], open(dest / "parts.json", "w"), indent=1)
    p = outside.sheet(dest / "model.mpd", dest / "views.png", LDRAW)
    if p.returncode:
        raise RuntimeError("could not render the original: " + p.stderr[-2000:])


def make_workspace(original: Path, work: Path, earlier: dict | None = None) -> None:
    """A fresh workspace. `earlier` maps the name of an earlier level to the folder of its finished workspace
    (only when the levels are done one after another)."""
    remove(work)
    work.mkdir(parents=True)
    shutil.copytree(original, work / "original")
    (work / "build.py").write_text(TEMPLATE)
    for lv, done in (earlier or {}).items():
        d = work / "earlier" / lv
        d.mkdir(parents=True)
        for name in ("build.py", "render.png"):
            if (done / name).exists():
                shutil.copy(done / name, d / name)
    for p in [*(work / "original").iterdir(), work / "original"]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))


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


def guide() -> str:
    """BrickAgent's own manual for agents (scripts/prompt.md of BrickAgent, MIT), from its first heading up to,
    not including, its 'Judging' section. Taken word for word."""
    text = (HERE / "brickagent_scripts" / "prompt.md").read_text()
    return text[text.index("# Building with BrickAgent"):text.index("## Judging")].rstrip() + "\n"


def prompt(f: dict, level: str, earlier: tuple = (), target: dict | None = None) -> str:
    n, lim = f["n"], f["limits"][level]
    az = outside.VIEWS
    before = ""
    if earlier:
        before = "\nYour earlier redesigns of this model are in `earlier/`: " + ", ".join(
            f"`{lv}/` (at most {f['limits'][lv]} pieces)" for lv in earlier) + ".\n"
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
    return f"""Your task is to redesign an existing LEGO model so that it uses fewer pieces.

The original model is in `original/` (read-only):
- `model.mpd`: the model ({n} pieces).
- `views.png`: four views of it at el={outside.EL}: az={az[0]} (top left), az={az[1]} (top right), az={az[2]} (bottom left), az={az[3]} (bottom right).
- `parts.json`: its pieces, as `{{part: {{color: quantity}}}}`.
{look_text}
Design a new model that looks as much like the original as possible and uses at most {lim} pieces. Write it in
`build.py`, whose `build()` returns the model.
{before}
{guide()}
{target_text}## Commands
- `validate` rebuilds the model from `build.py`, runs the official checks and prints a report. It exits 0 only when
  every check passes.
- `render` writes `render.png`: your model in the same four views as `original/views.png`.
- `render --az A --el E` writes `view.png`: your model from one angle. With `--original` it shows the original from
  that angle instead.
{compare_text}
## Requirements
- Use **at most {lim} pieces**.
- Use only the pieces of the original, up to the quantity of each part and color combination. Not all pieces must be
  used. `from brickagent import catalog` gives access to `catalog.stock()`: `{{stem: {{color_name: count}}}}`.
  `catalog.stock()[stem]` gives a part's available colors and counts.

  `check(model)` enforces quantities across all occurrences, including repeated subassemblies and inherited colors.
- The model must be one connected object: `len(connections(model).components)` must be 1.
- The model must pass `check(model)` with default settings: exact authored joins, collision checking and rigid-body
  stability.
- Render your model and compare it with the views of the original, then refine it as needed. Passing the checks alone
  is insufficient.
{target_rule}
Deliver `build.py`. Put anything that runs the build (checks, renders, exports) under `if __name__ == "__main__":` so
the build can be imported. The official validation runs the same checks as `validate` on your final `build.py`.
"""


if __name__ == "__main__":
    print(prompt(facts(sys.argv[1]), sys.argv[2]))
