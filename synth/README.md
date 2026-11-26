# Synthetic build utilities

`build_video.py` and `build_gatehouse.py` render procedural scenes inside Blender.
`make_sheet.py` combines existing step stills for inspection; it does not render scenes,
change ground truth, or run model evaluation. It requires Python and Pillow.
`check_artifacts.py`, `report_results.py`, and `verify_results.py` use only the Python
standard library to inspect artifacts, summarize scores, and verify saved result files
without Blender, Pillow, or API credentials.

## Check render artifacts

Before making a sheet or choosing media for an evaluation, check the corresponding
files from the repository root:

```bash
python3 synth/check_artifacts.py synth/out_gatehouse --for sheet
python3 synth/check_artifacts.py synth/out_gatehouse --for video
python3 synth/check_artifacts.py synth/out_gatehouse --for final_frame
python3 synth/check_artifacts.py synth/out_gatehouse --for step_stills --json
```

| `--for` | Files checked, in addition to `gt.json` |
|---|---|
| `sheet` (default) | `steps/step_{ID:02d}.jpg` for each GT step, following list order |
| `video` | `assembly.mp4` |
| `final_frame` | `steps/step_{N-1:02d}.jpg`, where N is the number of GT steps |
| `step_stills` | `steps/step_00.jpg` through `steps/step_{N-1:02d}.jpg` |

GT must contain a nonempty `steps` list with unique, nonnegative integer step IDs and
nonempty `colour` and `part` strings. For sheets, visibility values must be in [0, 1]
or absent/null. Sheets support sparse IDs; evaluation modes require IDs `0..N-1` in
list order, matching the current evaluator's assumptions.

Exit codes are **0** for valid basic metadata and all requested files present/nonempty,
**1** for missing, empty, unreadable, or non-file media paths, and **2** for invalid or
unreadable GT/arguments. `--json` reports every requested file and its status; GT errors
produce an `error` field. Argument usage errors are printed by argparse on stderr.

These are file checks: a successful result does not establish that images/video decode,
that visibility labels are correct, or that a scene supports `eval_gemini.py`'s
gatehouse-specific questions and role/colour lookups. No media is rendered or repaired.

## Make a step sheet

Run from the repository root after generating the gatehouse step stills:

```bash
blender -b -P synth/build_gatehouse.py -- --out synth/out_gatehouse --no-video
uv run --with pillow python synth/make_sheet.py synth/out_gatehouse
```

If Pillow is already installed, use `python3 synth/make_sheet.py synth/out_gatehouse`.
The input directory must contain:

```text
out_gatehouse/
  gt.json
  steps/
    step_00.jpg
    step_01.jpg
    ...
```

The result is `steps_sheet.jpg` in the same directory, replacing an existing sheet on
success. The layout remains four columns of 480 × 270 tiles with GT labels. Tiles follow
the order of the `steps` list in `gt.json`; step IDs select image filenames and need not
be consecutive. Duplicate IDs are rejected. Missing/null visibility is shown as `n/a`;
the tool does not infer or recalculate visibility. Missing images and invalid metadata
produce an actionable error and a nonzero exit code before saving the sheet.

The tool tries installed Arial/DejaVu fonts, then Pillow's built-in font. To choose a
font explicitly, pass `--font /path/to/font.ttf`. A missing explicit font is an error.
Run `uv run --with pillow python synth/make_sheet.py --help` for usage.

## What is included in the example

`example_gatehouse/` includes `gt.json`, the already-generated `steps_sheet.jpg`, and
saved Gemini answers/summaries. It does **not** contain the individual `steps/*.jpg`
images, `assembly.mp4`, or Blender scene. View the committed sheet directly, or render
into a new output directory as above before creating another sheet. Remove `--no-video`
from the Blender command when a video is needed. Evaluation additionally requires the
`google-genai` package and `GEMINI_API_KEY`; sheet creation requires neither.

For example, this command reports the missing video and exits with status 1:

```bash
python3 synth/check_artifacts.py synth/example_gatehouse --for video
```

## Summarize saved evaluation results

To review existing scores without making API calls or importing `eval_gemini.py`:

```bash
# Print a Markdown summary; write no files.
python3 synth/report_results.py synth/example_gatehouse/gemini_v2

# Export into a NEW directory whose parent already exists.
python3 synth/report_results.py synth/example_gatehouse/gemini_v2 --out synth/out_report_gatehouse
```

The committed example contains six records (two models × three conditions), each with
11 scored questions and only one run. The export contains:

| File | Contents |
|---|---|
| `summary.md` | Per-model/condition mean scores, run counts and IDs, and per-source totals |
| `runs.csv` | One row per record with total score, question count, mean score, and recorded duration |
| `questions.csv` | One row per record/question with the saved answer as JSON and its saved score |
| `manifest.json` | Relative source filenames, byte sizes, SHA-256 hashes, and question IDs |

The example produces six data rows in `runs.csv` and 66 in `questions.csv`. Run IDs are
preserved, including gaps. Answers keep their original values, including lists and nulls.
The report aggregates stored scores as `sum(scores) / number_of_scored_items`; fractional
scores remain fractional. It does not infer question categories, recompute correctness,
or modify the evaluator's original `summary.md`. A single run cannot measure variability.

Point the tool at one result directory (`gemini/` or `gemini_v2/`). It reads every direct
`*.json` entry as a record and ignores other extensions; it does not recurse. Each record
must have a nonempty `model` and `condition`, a nonnegative integer `run`, and nonempty
`scores` with finite numeric values in [0, 1]. `answers` must contain exactly the same
question IDs as `scores`. Optional `seconds` must be finite and nonnegative, or null.

Malformed files, duplicate JSON keys, repeated `(model, condition, run)` identities, or
mixed question ID sets cause the entire report to fail, with the offending filename.
Records with absent answers are rejected for review, even if the evaluator stored a
score for them. Nothing is silently dropped or counted as zero. Matching question IDs
still do **not** prove matching prompts, GT, media, or resolved model versions; combine
only records you know belong to the same experiment configuration. Available records
do not establish that all planned trials or model/condition combinations are present.

Exit code **0** means the report succeeded; **2** means invalid inputs/arguments or an
output error. Input validation completes before the output directory is created. An
existing destination is always refused, including an empty directory: use another name
for a subsequent export. Default stdout mode does not write anything. `synth/out*/`
reports are already ignored by Git; commit only a deliberately selected report if needed.

Hashes describe the exact result bytes read during export. They do not reconstruct the
original model request or certify the original media/GT. Keep the source result files
alongside any shared export so teammates can inspect and compare those hashes.

## Verify shared result files

After exporting a report, check that its source JSON files still match the manifest:

```bash
python3 synth/verify_results.py synth/example_gatehouse/gemini_v2 --manifest synth/out_report_gatehouse/manifest.json
```

Use `--json` for full expected/actual byte counts and SHA-256 digests, or use the default
text output for a short summary with one line per issue. The verifier reads files only;
it does not update results, manifests, reports, or model scores. It also works with a
copied result directory on a teammate's machine because paths in the manifest are
relative filenames. Keep the manifest in the separate report directory as exported.

The command checks every manifest entry and reports any additional direct `*.json`
entries in the result directory. Non-JSON files and nested directories' contents are
ignored, matching the report exporter's nonrecursive input scope. A same-length edit
still fails the SHA-256 check, including whitespace-only changes to JSON.

| Exit code | Meaning |
|---|---|
| `0` | Every listed file has the expected bytes/hash, and no extra JSON entries exist |
| `1` | A listed file is missing, unreadable, not a regular file, changed in size/hash, or an extra JSON entry exists |
| `2` | Invalid/unreadable manifest, invalid/inaccessible result directory, or invalid arguments |

JSON output contains `matches`, per-status `counts`, `files`, and `unexpected_files`.
Input errors produce an `error` field; argparse usage errors go to stderr. Manifests
must use schema version 1, contain unique direct `.json` filenames (no path components
or colons), nonnegative integer byte counts, and 64-character hexadecimal hashes.

This checks the original result-file bytes only. It does not verify the exported
Markdown/CSV tables, scientific correctness, prompts, media, or the authenticity of
the supplied manifest. Use the manifest from the report you intend to compare against;
regenerating it after editing results establishes a new snapshot, not a match to the old one.

## Tests

```bash
uv run --with pillow python -B -m unittest discover -s tests -v
```

These tests use temporary fixtures and mocked downloads. They do not need Blender,
the LDraw library, or model API credentials. Installing Pillow may require network
access, but the tests themselves are offline. With plain Python and no Pillow, the
sheet tests are explicitly skipped while the downloader tests still run.
The artifact checks and result reports also run with plain Python. Their tests cover
missing/invalid files, per-condition requirements, aggregation, duplicate/mixed records,
CSV answer round trips, checksums, output preservation, and execution from another directory.
Manifest verification tests additionally cover export/verification round trips, same-size
edits, missing/extra files, invalid manifest paths/schema, and read-only behavior.
