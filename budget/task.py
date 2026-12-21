"""One redesign task: the files an agent is given, and the text it is given.

Run with the BrickAgent environment (../.venv-brick). Used by run_pilot.py; on its own it prints a prompt:
    ../.venv-brick/bin/python task.py 6695-1 quarter [--reference] [--plan]

An agent works in a workspace that holds
    original/model.mpd    the original, in BrickAgent's own file form
    original/views.png    four views of it, from BrickAgent's own renderer (the one the agent's `render` uses)
    original/parts.json   its pieces: {part: {colour name: quantity}}  (what BRICKAGENT_SET points to)
    build.py              the one file the agent writes; build() returns the model
    target/boxes.png      only with the reference picture: the original as at most N one-colour boxes (reference.py)
The files in original/ and target/ are read-only. The agent's commands are in agent_tools/ (validate, render).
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


def blender_command() -> str:
    """Blender: $BLENDER if set; on macOS the application in /Applications (the one the reported pictures were made
    with), then `blender` on PATH; elsewhere `blender` on PATH, then the usual install folder."""
    override = os.environ.get("BLENDER")
    if override:
        return shutil.which(override) or override
    if sys.platform == "darwin":
        for applications in (Path("/Applications"), Path.home() / "Applications"):
            app = applications / "Blender.app/Contents/MacOS/Blender"
            if shutil.which(str(app)):
                return str(app)
    on_path = shutil.which("blender")
    if on_path:
        return on_path
    if os.name == "nt":
        program_files = Path(os.environ.get("ProgramW6432") or os.environ.get("ProgramFiles", r"C:\Program Files"))
        candidates = sorted((program_files / "Blender Foundation").glob("Blender*/blender.exe"), reverse=True)
    else:
        candidates = []
    return next((str(path) for path in candidates if shutil.which(str(path))), "blender")


BLENDER = blender_command()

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
    read_only(work / "original")


def original(file: str) -> Path:
    """The original as agents get it, for scripts that run outside a set of runs; made on first use."""
    dest = DATA / "budget_runs" / "originals" / file
    if not (dest / "model.mpd").exists():
        make_original(file, dest)
    return dest


def read_only(folder: Path) -> None:
    for p in [*folder.iterdir(), folder]:
        os.chmod(p, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR if p.is_dir() else 0))


def add_reference(work: Path, limit: int) -> int:
    """Put the reference picture for this part limit into the workspace, read-only. Returns the number of boxes."""
    import reference

    d = work / "target"
    d.mkdir()
    level = reference.merge(work / "original" / "model.mpd", [limit])["levels"][limit]
    reference.write_picture(level["views"], d / "boxes.png")
    read_only(d)
    return len(level["boxes"])


def guide() -> str:
    """BrickAgent's own manual for agents (scripts/prompt.md of BrickAgent, MIT), from its first heading up to,
    not including, its 'Judging' section. Taken word for word."""
    text = (HERE / "brickagent_scripts" / "prompt.md").read_text(encoding="utf-8")
    return text[text.index("# Building with BrickAgent"):text.index("## Judging")].rstrip() + "\n"


def prompt(f: dict, level: str, earlier: tuple = (), reference: bool = False, plan: bool = False,
           multiview: bool = False, minutes: int = 0) -> str:
    """The task text. Limits on the agent (time, calls) are not in it; they live in run_pilot.py. The one exception
    is `minutes`: when given, the text says how long the agent has (run_pilot.py --tell-limit).
    `plan` adds the order of work: describe the original as a thing, decide from that description what to build
    with the pieces allowed, build it, then check the model against the description."""
    n, lim = f["n"], f["limits"][level]
    az = outside.VIEWS
    before = ""
    if earlier:
        before = "\nYour earlier redesigns of this model are in `earlier/`: " + ", ".join(
            f"`{lv}/` (at most {f['limits'][lv]} pieces)" for lv in earlier) + ".\n"
    look_text = ""
    if reference:   # says what the picture is and nothing else: no numbers, no order of importance, no new requirement
        look_text = """
A rough look of the original is in `target/` (read-only):
- `boxes.png`: the original as coarse one-color boxes, seen from above and from the -z, +z, -x and +x sides.
"""
    order = ""
    if plan and not multiview:
        order = f"""
Work in this order, and keep your notes in `plan.md`:
1. Describe the original as a thing, not as bricks: what it depicts, its parts, how many there are of each, their
   colors, and their sizes compared with each other.
2. From that description alone, decide what the new model will be: for each item of the description, whether to show
   it, with which pieces of `parts.json`, and with how many. The pieces must add up to at most {lim}.
3. Build the model you decided on.
4. When it passes `validate`, render it and go through the items you decided to show. Note which ones can be seen in
   the renders, and revise the model for those that cannot.
"""
    if multiview:
        order += f"""
## Redesign workflow

1. Inspect the original views and inventory. List the main silhouette, proportions, count and placement of repeated
   parts, major color blocks, and small details that identify the subject. Rank them by how much they change what
   the viewer recognizes. Use only the original supplied here to decide what to preserve.
2. Allocate the {lim} pieces by assembly. Reserve count-critical parts and distinctive accents first, then budget
   a connected load-bearing core and the large pieces that establish length, height, width and color. Consider two
   layouts with different part allocations or silhouettes before committing to small details.
3. Build and validate a complete first candidate early. Run `render --compare` for `comparison.png` and inspect
   the eight matched rows, especially the near-level views. Record which features actually show up, the biggest
   silhouette or color errors, and where a part could do double duty. Save this build before making changes.
4. Build and validate a second candidate or a substantial revision addressing the biggest errors. Render it the
   same way. Keep whichever legal candidate better preserves the recognizable subject and its visible features
   across the eight views. If a revision fails, repair it or revert to the last passing build. Keep build.py
   self-contained and run `validate` again on the exact source you deliver.
"""
    clock = f"\nYou have {minutes} minutes. When the time is up, `build.py` is taken as it is.\n" if minutes else ""
    return f"""Your task is to redesign an existing LEGO model so that it uses fewer pieces.

The original model is in `original/` (read-only):
- `model.mpd`: the model ({n} pieces).
- `views.png`: four views of it at el={outside.EL}: az={az[0]} (top left), az={az[1]} (top right), az={az[2]} (bottom left), az={az[3]} (bottom right).
- `parts.json`: its pieces, as `{{part: {{color: quantity}}}}`.
{look_text}
Design a new model that looks as much like the original as possible and uses at most {lim} pieces. Write it in
`build.py`, whose `build()` returns the model.
{clock}{order}{before}
{guide()}
## Commands
- `validate` rebuilds the model from `build.py`, runs the official checks and prints a report. It exits 0 only when
  every check passes.
- `render` writes `render.png`: your model in the same four views as `original/views.png`.
- `render --az A --el E` writes `view.png`: your model from one angle. With `--original` it shows the original from
  that angle instead.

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

Deliver `build.py`. Put anything that runs the build (checks, renders, exports) under `if __name__ == "__main__":` so
the build can be imported. The official validation runs the same checks as `validate` on your final `build.py`.
"""


if __name__ == "__main__":
    print(prompt(facts(sys.argv[1]), sys.argv[2], reference="--reference" in sys.argv[3:],
                 plan="--plan" in sys.argv[3:], multiview="--multiview" in sys.argv[3:]))
