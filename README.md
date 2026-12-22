# Part-budget redesign of LEGO sets

Give an agent an official LEGO model and a part limit. Using only the model's own parts, the agent redesigns a
smaller version that should look as much like the original as possible. Limits: 3/4, 1/2, 1/4, 1/8 of the part count.

The agent builds with [BrickAgent](https://github.com/kulits/BrickAgent): it writes one `build.py`, checks it with
`validate` and looks at it with `render`. A design counts only if it stays within the limit, uses only the original's
parts, is one connected object and passes BrickAgent's check (exact joins, no collisions, stable).

This repository is the code and data of the report **[`report/main.pdf`](report/main.pdf)**, "Can VLMs Design with
Fewer Parts? Part-Budget Redesign of LEGO Sets" (CSCI-GA 2271 Computer Vision, Fall 2026, final project). The
report's experiments use 30 originals at the four limits, three models (GPT, Claude, DeepSeek) and three task
settings (plain, with a reference picture, with a given order of work).

## Layout

**The benchmark**

| Path | What it is |
| --- | --- |
| `data/originals_final.csv` | the 140 originals (LDraw OMR models, 100-400 parts, 12 kinds) |
| `data/originals/<file>/final.ldr`, `final.json` | each original and its part inventory |
| `data/pilot30.txt` | the 30 originals of the reported experiments |
| `check_originals.py`, `brick_groups.py`, `finalize_originals.py` | how the originals were checked with BrickAgent and chosen |
| `budget/task.py` | the workspace and the task text |
| `budget/run_pilot.py` | runs the agent in its sandbox (Codex CLI or Claude Code CLI), judges, renders, writes a results page |
| `budget/run_retry.py` | `run_pilot.py` with retries, for runs left alone for hours |
| `budget/checks.py` | the validity checks, shared by the agent's `validate` and the judging |
| `budget/agent_tools/` | the agent's commands: `validate`, `render` |
| `budget/outside.py`, `client.py`, `viewer_client.py` | rendering and record keeping outside the sandbox |
| `budget/brickagent_scripts/` | BrickAgent's prompt and validator, copied unchanged (MIT, see its LICENSE) |
| `render_omr.py` and `ldraw_*.py`, `deps_omr.py` | Blender renderer used for the result pictures and the judge's views |

**The evaluation**

| Path | What it is |
| --- | --- |
| `budget/features.py` | feature retention: a list of facts per original, each asked on the redesign |
| `budget/features_page.py` | the page on which a person reads the lists and marks lines to delete |
| `budget/features_compare.py` | tables from the feature answers: score per set of runs and level, one set against another |
| `budget/pairs.py` | which of two redesigns looks more like the original, asked pairwise in both orders |
| `budget/blind.py` | a person's blind choice between two redesigns, and how it agrees with the two automatic numbers |
| `budget/ask.py` | one question to a vision model (Codex CLI, read-only sandbox); used by `features.py`, `pairs.py`, `ground.py` |
| `budget/ground.py`, `ids.mjs` | ties each line of a feature list to the pieces that show it, and measures those pieces |
| `budget/order.py`, `order_page.py` | which lines are lost first as the budget shrinks, and what that goes together with |
| `data/features/<file>/list.json` | the feature list of each of the 30 originals (850 lines in all) |
| `data/features/<file>/parts/factors.json` | per list line: its pieces and their area, distance from the centre and colour contrast |
| `data/colour_distance.json` | colour distances between LDraw colours, read by `ground.py` |

**The report**

| Path | What it is |
| --- | --- |
| `report/main.pdf` | the report as submitted |
| `report/main.tex`, `figures/` | LaTeX source of an earlier draft of the report, and the figures; the text of `main.pdf` was revised after it |
| `report/scripts/` | compute every number and figure of the report from the stored runs |
| `data/budget_runs/pilot30_*/`, `pairs/` | the stored results of the reported runs (see "Reproducing the report") |

**Other**

| Path | What it is |
| --- | --- |
| `budget/model.py`, `reference.py`, `show_reference.py` | the reference picture: the original merged into at most N one-colour boxes |
| `budget/pictures.py`, `sheet.mjs` | drawing helpers |
| `*.cmd` next to the commands | Windows wrappers (see "Additions that are not in the report") |

## Setup (macOS)

```bash
uv venv .venv-brick --python 3.12
CFLAGS="-Dfdopen=fdopen" uv pip install --python .venv-brick/bin/python brickagent pillow
.venv-brick/bin/python -m bricknet fetch-meshes
npm ci --prefix "$(.venv-brick/bin/python -c 'from importlib.resources import files; print(files("brickagent") / "viewer")')"
```

The LDraw parts library goes to `data/ldraw/ldraw` (see BrickAgent's README for the snapshot it uses).
Versions used: brickagent 0.1.0, bricknet 0.1.1, numpy 2.5.5, scipy 1.18.1, pybullet 3.2.7, pillow 13.0.0,
Node 22, Blender, Codex CLI 0.163, Claude Code 2.1.335.

Keys of other services are read from `~/.config/<provider>/api_key`, never from the project, and are kept out of the
environment of the commands the model runs.

## Run

```bash
cd budget
# workspaces and prompts only, no model call
../.venv-brick/bin/python run_pilot.py --tag plain --originals 6695-1 --levels quarter,eighth --prepare
# the plain task
../.venv-brick/bin/python run_pilot.py --tag plain --originals 6695-1 --levels quarter,eighth --jobs 2
# the same with the reference picture
../.venv-brick/bin/python run_pilot.py --tag guided --originals 6695-1 --levels quarter,eighth --reference --jobs 2
# the task text also gives the order of work (describe, decide, build, check); with retries for long runs
../.venv-brick/bin/python run_retry.py -- --tag plan --originals 6695-1 --levels quarter,eighth --plan
# another model: Claude in the Claude Code CLI, or a model of another service through the Codex CLI
../.venv-brick/bin/python run_pilot.py --tag claude --agent claude --model claude-opus-5-5 --originals 6695-1 --levels quarter,eighth
../.venv-brick/bin/python run_pilot.py --tag deepseek --provider deepseek --model deepseek-flash --originals 6695-1 --levels quarter,eighth \
    --timeout 1200 --tell-limit   # 20 minutes per run, and the task text says so
```

Each (original, limit) is one run in a workspace of its own. A run that already has a result is skipped, so repeating
a command never calls the model twice. Results go to `data/budget_runs/<tag>/`.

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
../.venv-brick/bin/python features_compare.py --a plain --b guided
# pairwise: the original and two redesigns, the model says which looks more like it; every pair in both orders
../.venv-brick/bin/python pairs.py ask --tags plain guided --send
../.venv-brick/bin/python pairs.py fit --tags plain guided
# a person's blind choice on the same pairs, and how often each number agrees with it
../.venv-brick/bin/python blind.py page --name v1 --tags plain guided --levels quarter,eighth
../.venv-brick/bin/python blind.py score --name v1 results.json
```

The lists of the 30 originals in the repository are the ones the reported scores were computed with. Their status is
`filtered`: a person has not read them and frozen them, so the reported runs were judged with `--allow-unfrozen`.

### Which features are lost first

`ground.py` ties each line of a feature list to the pieces of the original that show it, once per original, and
measures those pieces. `order.py` then relates, per set of runs, the budget at which a line is lost to four numbers
of the line. `order.py` calls no model.

```bash
cd budget
# once per original; only `link --send` and `refine --send` call a model
for step in groups ids sheets; do ../.venv-brick/bin/python ground.py $step $(cat ../data/pilot30.txt); done
../.venv-brick/bin/python ground.py link $(cat ../data/pilot30.txt) --send
../.venv-brick/bin/python ground.py refine $(cat ../data/pilot30.txt) --send
../.venv-brick/bin/python ground.py measure $(cat ../data/pilot30.txt)
# per set of runs: the lines lost at each budget and the rank correlations
../.venv-brick/bin/python order.py pilot30_base_1
```

## Reproducing the report

The reported runs, all on the 30 originals of `data/pilot30.txt` at `three_quarters,half,quarter,eighth`:

| In the report | Set of runs | Options of `run_pilot.py` |
| --- | --- | --- |
| GPT, baseline, runs 1 and 2 | `pilot30_base_1`, `pilot30_base_2` | `--model gpt-6-astra` (45 minutes per run, the default) |
| GPT, reference image, runs 1 and 2 | `pilot30_ref_1`, `pilot30_ref_2` | `--reference` |
| GPT, plan first | `pilot30_plan_1` | `--plan` |
| Claude | `pilot30_claude` | `--agent claude --model claude-opus-5-5`; the 18 runs that took more than 20 minutes were run again with `--timeout 1200 --tell-limit` |
| DeepSeek | `pilot30_deepseek_t20` | `--provider deepseek --model deepseek-flash --timeout 1200 --tell-limit` (68 of the 120 runs through `--provider openrouter --model deepseek/deepseek-v4.1-flash`) |

Every set was judged with `features.py judge --tag <set> --allow-unfrozen --send`; the pairwise comparison is
`pairs.py ask --tags pilot30_base_1 pilot30_base_2 pilot30_plan_1 --send`.

Run outputs are large and stay out of the repository, except the small files the numbers are computed from. For
each of the 840 reported runs, `data/budget_runs/<set>/<file>/<level>/` holds:

- `result.json`: the settings of the run, time, commands, token use, and the verdict of the validity checks
- `features/answers.json`: the judge's answer to every line of the feature list
- `work/build.py`: the design itself

and `data/budget_runs/pairs/<file>/<pair>/answer.json` holds the pairwise answers. With these, the following
recompute the report's numbers without calling a model (run from `report/scripts/`):

```bash
../../.venv-brick/bin/python stats.py           # every number quoted in the text and tables -> figures/stats.json
../../.venv-brick/bin/python stats2.py          # pairwise preference, the 30 originals, sizes -> figures/stats2.json
../../.venv-brick/bin/python make_images.py     # data files of the plots
../../.venv-brick/bin/python make_table.py      # a table of the 30 originals with their scores
../../.venv-brick/bin/python overview_rows.py   # the rows of the overview figure
```

In the 15 `result.json` that record a command or an error message naming a folder of the machine the runs were
made on, the project folder is written `<project>` and the home folder `<home>`.

`outside_access.py` (which runs read files outside their workspace; its result is `figures/excluded.json`) reads
the complete command logs, and `studio.py` (the pictures of models) renders from the complete run folders. Neither
is in the repository; their outputs are kept in `report/figures/`.

Names differ between the report and the code:

| Report | Code |
| --- | --- |
| valid design | legal |
| checklist item | line (of a feature list) |
| retained, feature retention | kept, score |
| survival | `stays` |
| order | `place` |
| offset | `away` |
| baseline | plain |
| reference image | reference picture |

## The reference picture

`reference.py` turns the original into at most N one-colour boxes, N being the part limit:

1. Every part that can be seen from outside is a box in its own colour.
2. One step merges two neighbouring groups of parts into one box, the box around both, in one of their two colours.
3. The cost of a step is how much farther the boxes then look from the original, seen from above and from the four
   sides: a pixel counts 1 where the outline is wrong, and the colour difference as the eye sees it (CIELAB) where the
   colour is wrong. The cheapest step is taken; steps that cost the same are taken together.
4. Merging stops at N boxes. The agent gets the five views as one picture, `target/boxes.png`, and two lines in the
   task text that say what it is. It gets no numbers, no score and no new command.

```bash
cd budget
# the reference picture alone, no model call
../.venv-brick/bin/python reference.py 6695-1 --levels quarter,eighth
../.venv-brick/bin/python show_reference.py 6695-1=left
```

## Additions that are not in the report

These were added after the experiments. They change nothing in the settings above: the task text, the agent's
commands and its environment are the ones of the reported runs unless one of them is asked for.

### Multi-view workflow (`--multiview`)

`run_pilot.py --multiview` adds a "Redesign workflow" to the task text: allocate pieces to distinctive features and
a connected core, then validate and compare two layouts or a substantial revision. Only in these runs the agent's
`render` also has `--compare`, which shows the original and the candidate side by side at the eight evaluation
angles. The judging is the same. If the final build fails, up to three earlier passing snapshots of the run are
tried through the same judge. An example on one original:

```bash
cd budget
../.venv-brick/bin/python run_pilot.py --tag multiview --multiview --originals 6695-1 --levels quarter,eighth
../.venv-brick/bin/python features.py views --tag multiview --levels quarter,eighth
../.venv-brick/bin/python features.py judge --tag multiview --levels quarter,eighth --allow-unfrozen --send
../.venv-brick/bin/python features_compare.py --a plain --b multiview
../.venv-brick/bin/python pairs.py ask --tags plain guided multiview --levels quarter,eighth --send
../.venv-brick/bin/python pairs.py fit --tags plain guided multiview --levels quarter,eighth
```

To measure a gain, run it and the plain task on the same originals and budgets with the same model, effort and
time limit, and report the number of valid designs next to the scores.

### Windows

The scripts also start on Windows (PowerShell: `. .\.venv-brick\Scripts\Activate.ps1`, then `python run_pilot.py ...`
in `budget`; Blender is found on `PATH` or through `BLENDER`). The Codex CLI has no workspace sandbox there, so the
agent is not confined to its workspace: such runs are for development and are not comparable with the reported ones.

## Sources

The originals are cut from files of the [LDraw Official Model Repository](https://omr.ldraw.org/); each `final.ldr`
names its source in its header. LEGO is a trademark of the LEGO Group, which does not sponsor or endorse this work.
