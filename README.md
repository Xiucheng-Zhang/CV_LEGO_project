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
| `budget/run_retry.py` | `run_pilot.py` with retries, for runs left alone for hours |
| `budget/checks.py` | the checks, shared by the agent's `validate` and the judging |
| `budget/agent_tools/` | the agent's commands: `validate`, `render` |
| `budget/outside.py`, `client.py`, `viewer_client.py` | rendering and record keeping outside the sandbox |
| `budget/model.py` | an LDraw model as geometry: its parts, their boxes and colours, which part is seen where |
| `budget/reference.py` | the method: the original merged into at most N one-colour boxes, given to the agent as one picture |
| `budget/show_reference.py` | the reference picture of an original at each limit, side by side |
| `budget/show_runs.py` | one picture per limit: every original and the designs of two or more sets of runs |
| `budget/measure.py` | measures that call no model: outline overlap, size of a design, size expected from the part list |
| `budget/pictures.py` | drawing helpers |
| `budget/features.py` | evaluation: how many of the original's features a redesign keeps (a frozen list of facts per original, each asked on the redesign) |
| `budget/features_page.py` | the page on which a person reads the lists and marks lines to delete |
| `budget/features_compare.py` | tables from the feature answers: score per set of runs and level, one group of runs against another |
| `budget/pairs.py` | evaluation: which of two redesigns looks more like the original, asked pairwise and fitted to one scale |
| `budget/blind.py` | a person's blind choice between two redesigns, and how it agrees with the two automatic numbers |
| `budget/ask.py` | one question to a vision model (Codex CLI, read-only sandbox); used by `features.py` and `pairs.py` |
| `budget/night_report.py` | one page that puts a new set of runs next to the earlier ones: numbers on top, pictures below |
| `budget/tried/` | earlier versions of the method, kept for the record; see its README for what each was and why it was dropped |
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
# the same with the reference picture
../.venv-brick/bin/python run_pilot.py --tag guided --originals 6695-1 --levels quarter,eighth --reference --jobs 2
# one picture per level: original, plain, guided
../.venv-brick/bin/python show_runs.py quarter,eighth plain=plain guided=guided
# the reference picture alone, no model call
../.venv-brick/bin/python reference.py 6695-1 --levels quarter,eighth
../.venv-brick/bin/python show_reference.py 6695-1=left
# how much the designs of a set of runs shrink, and the size expected from the part list
../.venv-brick/bin/python measure.py sizes plain
# two conditions, each run twice: the gap between two runs of one condition, and the gap between the conditions
../.venv-brick/bin/python measure.py repeats plain_1,plain_2 guided_1,guided_2
# the task text also gives the order of work (describe, decide, build, check); with retries for long runs
../.venv-brick/bin/python run_retry.py -- --tag plan --originals 6695-1 --levels quarter,eighth --plan
```

## The reference picture

`reference.py` turns the original into at most N one-colour boxes, N being the part limit:

1. Every part that can be seen from outside is a box in its own colour.
2. One step merges two neighbouring groups of parts into one box, the box around both, in one of their two colours.
3. The cost of a step is how much farther the boxes then look from the original, seen from above and from the four
   sides: a pixel counts 1 where the outline is wrong, and the colour difference as the eye sees it (CIELAB) where the
   colour is wrong. The cheapest step is taken; steps that cost the same are taken together.
4. Merging stops at N boxes. The agent gets the five views as one picture, `target/boxes.png`, and two lines in the
   task text that say what it is. It gets no numbers, no score and no new command.

Results go to `data/budget_runs/<tag>/` (not in the repository).

## Evaluation

Two numbers per design, both from a vision model that sees eight pictures of the design, and a check of both
against a person. No step calls a model unless it is given `--send`; without it the step writes what it would send
and stops. `--fake` answers by chance, to test the scripts.

```bash
cd budget
# eight pictures of every original and every design of a set of runs
../.venv-brick/bin/python features.py views --tag plain
# the list of each original: a description of at most 50 words, rewritten one fact per line
../.venv-brick/bin/python features.py draft --tag plain --send
# the list is asked on the original itself; lines answered no are dropped
../.venv-brick/bin/python features.py filter --tag plain --send
# a person reads the lists and deletes lines that should not be there, then the lists are final
../.venv-brick/bin/python features_page.py page --tag plain
../.venv-brick/bin/python features_page.py apply marks.json
../.venv-brick/bin/python features.py freeze --tag plain
# every design is asked the list of its original; the score is the share of lines that are true of it
../.venv-brick/bin/python features.py judge --tag plain --send
../.venv-brick/bin/python features.py judge --tag guided --send
../.venv-brick/bin/python features_compare.py --a plain --b guided
# pairwise: the original and two redesigns, the model says which looks more like it; every pair in both orders
../.venv-brick/bin/python pairs.py ask --tags plain guided --send
../.venv-brick/bin/python pairs.py fit --tags plain guided
# a person's blind choice on the same pairs, and how often each number agrees with it
../.venv-brick/bin/python blind.py page --name v1 --tags plain guided --levels quarter,eighth
../.venv-brick/bin/python blind.py score --name v1 results.json
```

Lists are kept in `data/features/<file>/list.json`, answers next to each design under `data/budget_runs/`.

### Multi-view redesign benchmark

`run_pilot.py --multiview` asks the agent to allocate pieces to distinctive features and a connected core, then
validate and compare two layouts or a substantial revision. `render --compare` shows the original and candidate
side by side at the eight evaluation angles. The official judge still rebuilds the final source and enforces
the same inventory, budget, connectivity, joins, collisions, and stability checks. If the final build fails,
the pilot tries up to three previous passing snapshots through the official judge. Generation uses the original
and its inventory. The feature checklist and pairwise answers are used only during evaluation.

From the repository root, activate the BrickAgent environment and enter `budget`. On macOS with Bash:

```bash
source .venv-brick/bin/activate
cd budget
```

On Windows with PowerShell:

```powershell
. .\.venv-brick\Scripts\Activate.ps1
Set-Location budget
```

The benchmark commands are identical in both shells. With the existing `plain` and `guided` results for
`6695-1` and its reviewed, frozen feature list, run the following:

```text
python run_pilot.py --tag multiview --multiview --originals 6695-1 --levels quarter,eighth
python features.py views --tag plain --levels quarter,eighth
python features.py views --tag guided --levels quarter,eighth
python features.py views --tag multiview --levels quarter,eighth
python features.py judge --tag plain --levels quarter,eighth --name multiview_bench --send
python features.py judge --tag guided --levels quarter,eighth --name multiview_bench --send
python features.py judge --tag multiview --levels quarter,eighth --name multiview_bench --send
python features_compare.py --a plain --b multiview --name multiview_bench
python features_compare.py --a guided --b multiview --name multiview_bench
python pairs.py ask --tags plain guided multiview --levels quarter,eighth --send
python pairs.py fit --tags plain guided multiview --levels quarter,eighth
```

The pilot and `--send` commands use the model. Check that every pilot result passes the official judge and
each render command reports `failed: none`. Feature and pairwise comparisons omit invalid designs, so report
the legal completion count alongside the scores. `6695-1` is a smoke benchmark. To measure improvement across
originals, rerun all three methods on the same held-out originals and budgets, review and freeze their feature
lists once, and compare matched results at each budget. Keep the model, effort, and time limit fixed.

The repository holds the lists of the 30 originals of the pilot (850 lines), the ones its scores were computed
with. Their status is `filtered`: a person has not yet read them and frozen them, so the pilot was judged with
`--allow-unfrozen`.

## Sources

The originals are cut from files of the [LDraw Official Model Repository](https://omr.ldraw.org/); each `final.ldr`
names its source in its header. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this work.
