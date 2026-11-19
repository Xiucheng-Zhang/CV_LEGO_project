# 2026-11-19 — Offline experiment artifact checks and result reports

The user requested a larger peripheral contribution on a separate branch. Codex added
two standard-library-only utilities, their regression tests, and usage documentation.
This entry supplements `docs/agent_log.md`; it does not declare the team's course track
or record a human review. Existing rendering, evaluation, scoring, and data-pipeline
implementations were not modified.

## Observations and implementation

The committed gatehouse example has ground truth and six saved Gemini result records,
but no individual step stills or video. A contact sheet is not a substitute for those
inputs to the evaluator. `synth/check_artifacts.py` checks basic GT metadata and the
nonempty, readable files needed by each media condition or sheet creation. Text and
JSON reports distinguish incomplete media from invalid metadata. Sheet mode supports
sparse step IDs; evaluation modes enforce the existing evaluator's sequential-ID
assumption. The tool does not decode media or validate gatehouse-specific questions.

`synth/report_results.py` reads saved answer/score records without importing the evaluator
or calling an API. It prints a Markdown summary or exports a new directory containing
`summary.md`, `runs.csv`, `questions.csv`, and `manifest.json`. The tables preserve
fractional scores, run IDs, and original answers. The manifest hashes the same input
bytes that were parsed. Existing output directories are refused.

The report rejects duplicate run identities, duplicate JSON keys, invalid scores,
missing answer IDs, and mixed question ID sets. Matching IDs alone cannot certify
that records share the same prompts/GT/media. Hashes identify saved result files, not
the original model requests. Run counts describe available records, and single-run
groups do not establish variability or statistical significance.

## Tooling and validation

- Codex used Python, temporary fixtures, and Git to implement and inspect the changes.
  No model API calls, dataset downloads, or Blender renders were needed.
- Twenty new tests cover condition-specific media requirements, file states, invalid
  metadata, sparse/reordered IDs, permissions, result aggregation, duplicate/mixed
  records, fractional/invalid scores, CSV answer round trips, SHA-256 hashes, preserved
  sources and destinations, and execution from another working directory.
- All 47 tests passed locally with Python 3.9.6 and Pillow 11.3.0. Both new CLIs also
  ran from a temporary directory using `python3 -I -S`, without site packages.
- A real-example export produced six run rows, 66 question rows, and six verified
  source hashes. The per-run totals and rounded means matched the existing summary.
  Each model/condition has one run; no additional model results were generated.
- On the real example, media checks reported 23 missing stills for sheet/step-stills
  modes, one missing final frame, and one missing video, each with expected exit code 1.
  All example file contents and modification times were unchanged after checking and
  exporting. Generated reports stayed in a temporary directory.
- This branch starts at main after the local-download-check contribution was merged.
  The earlier CI branch was still separate; the test results here are local results,
  not a claim of cross-platform CI coverage. Team review remains outstanding.
