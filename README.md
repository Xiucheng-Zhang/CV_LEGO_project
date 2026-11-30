# Part-budget redesign

Give an agent an official LEGO model and a part limit. Using only the model's own parts, the agent redesigns a
smaller version that should look as much like the original as possible. Limits: 3/4, 1/2, 1/4, 1/8 of the part count.

The agent builds with [BrickAgent](https://github.com/kulits/BrickAgent): it writes one `build.py`, checks it with
`validate` and looks at it with `render`. A design counts only if it stays within the limit, uses only the original's
parts, is one connected object and passes BrickAgent's check (exact joins, no collisions, stable).

## Layout

| Path | What it is |
| --- | --- |
| `data/originals_final.csv` | the 140 originals (LDraw OMR models, 100-400 parts, 12 kinds) |
| `data/originals/<file>/final.ldr`, `final.json` | each original and its part inventory |
| `budget/run_pilot.py` | runs the agent (Codex CLI in its sandbox), judges, renders, writes a results page |
| `budget/task.py` | the workspace and the prompt |
| `budget/checks.py` | the checks, shared by the agent's `validate` and the judging |
| `budget/agent_tools/` | the agent's commands: `validate`, `render` |
| `budget/outside.py`, `client.py`, `viewer_client.py` | rendering and record keeping outside the sandbox |
| `budget/parts_boxes.py` | current method: the original merged into N one-colour boxes, given as a reference picture |
| `budget/blocks3d.py`, `coarse.py`, `look.py`, `parts_merge.py`, `blur_*.py` | earlier versions of the method, kept for the record |
| `budget/show_runs.py`, `compare_runs.py` | side-by-side pictures of two or more sets of runs |
| `budget/brickagent_scripts/` | BrickAgent's prompt and validator, copied unchanged (MIT, see its LICENSE) |
| `render_omr.py` and `ldraw_*.py`, `deps_omr.py` | Blender renderer used for the result pictures |

## Setup (macOS)

```bash
uv venv .venv-brick --python 3.12
CFLAGS="-Dfdopen=fdopen" uv pip install --python .venv-brick/bin/python brickagent pillow
.venv-brick/bin/python -m bricknet fetch-meshes
npm ci --prefix "$(.venv-brick/bin/python -c 'from importlib.resources import files; print(files("brickagent") / "viewer")')"
```

The LDraw parts library goes to `data/ldraw/ldraw` (see BrickAgent's README for the snapshot it uses).
Versions used: brickagent 0.1.0, bricknet 0.1.1, numpy 2.5.5, scipy 1.18.1, pybullet 3.2.7, pillow 13.0.0,
Node 22, Blender, Codex CLI 0.163.

## Run

```bash
cd budget
# workspaces and prompts only, no model call
../.venv-brick/bin/python run_pilot.py --tag plain --originals 6695-1 --levels quarter,eighth --prepare
# the plain task
../.venv-brick/bin/python run_pilot.py --tag plain --originals 6695-1 --levels quarter,eighth --jobs 2
# the same with the reference picture (parts_boxes.py)
../.venv-brick/bin/python run_pilot.py --tag guided --originals 6695-1 --levels quarter,eighth --guide boxes --jobs 2
# one picture per level: original, plain, guided
../.venv-brick/bin/python show_runs.py quarter,eighth plain=plain guided=guided
```

Results go to `data/budget_runs/<tag>/` (not in the repository).

## Sources

The originals are cut from files of the [LDraw Official Model Repository](https://omr.ldraw.org/); each `final.ldr`
names its source in its header. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this work.
