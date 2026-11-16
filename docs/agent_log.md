# Agent-assisted development log

This records observed tool use and verification for individual contributions. It is not
a declaration of the team's course track or a claim of completed human review.

## 2026-11-10 — Restore OMR downloads from the committed index

### Problem and contribution

A fresh clone contains `lego_omr/data/sets.json` but not the model files. The previous
downloader scheduled only sets without a `models` field, so the committed metadata made
it skip every download. In the inspected checkout, all 1,836 indexed model files were
missing and the old scheduling condition produced zero pending sets.

The fix checks local file presence and recorded size, restores incomplete files using
cached URLs, preserves complete siblings, and writes downloads through temporary files
before replacing their destinations. Failed sets now produce a nonzero exit status.

### Tooling and division of work

- The user requested a concrete project contribution on a separate GitHub branch.
- Codex inspected the downloader, wrote the implementation and regression tests, updated
  the reproduction instructions, and ran the checks below using Python and Git.
- The GitHub connector could not access this repository. Git access succeeded after the
  shell's network restriction was lifted for the authorized repository operations.
- The implementation and tests were agent-authored. Team review and the final course
  walkthrough remain human responsibilities; no human review is recorded in this entry.

### Failures and how the result was checked

- The original script confused metadata availability with local data availability.
  A fresh-clone regression reproduced the resulting missing-file failure before the fix.
- The initial test run also exposed unclosed index and log files; these are now managed
  with context managers.
- Regression cases exercise fresh-clone recovery, complete-file skipping, empty/truncated
  files, partial sets, discovery of an uncached set, empty responses, network failure,
  failure/retry exit codes, failed replacement cleanup, and the set download limit.
- Tests use temporary directories and mocked responses, so they do not download the
  dataset or modify the committed index. Run from the repository root:
  `python3 -B -m unittest discover -s tests -v`.
  All 10 tests passed with Python 3.9.6 after the fix; `git diff --check` also passed.
- A separate live smoke check restored set `3704-1` (one indexed MPD, 1,013 bytes) in a
  temporary directory, checked its size and `0 FILE` marker, then ran the downloader again
  with network calls forbidden. The second run scheduled zero sets and passed.

### Limits

The complete dataset was not downloaded again. Size checks cannot detect same-size
corruption, and no content hashes or upstream snapshot pinning were added. This change
does not validate the model geometry, assembly labels, or existing VLM experiment claims.

## 2026-11-14 — Make the step-sheet utility portable

### Problem and contribution

`synth/make_sheet.py` required a macOS-specific Arial path and executed immediately
when imported. It also raised tracebacks for missing arguments, absent stills, malformed
GT, and null visibility values. Using step IDs as tile positions silently placed sparse
IDs outside the allocated sheet, while duplicate IDs overwrote the same tile.

The utility now has a guarded CLI, optional `--font`, installed-font and embedded-font
fallbacks, explicit input errors, and `n/a` for unavailable visibility. List order controls
tile placement; the original IDs still select the image filenames and appear in labels.
The default four-column layout, tile size, output filename, and JPEG quality are retained.
The new `synth/README.md` documents dependencies and explains why the committed example
cannot regenerate a sheet without its separately rendered step images.

### Tooling and verification

- The user requested peripheral maintenance and upload to a separate branch. Codex
  authored the code, tests, and documentation. This change touches the sheet utility
  and supporting files; it does not modify rendering, evaluation, GT, or model outputs.
- The font failure was reproduced by making all installed font files unavailable in a
  regression test. Other tests reproduced missing-input, metadata, and layout problems
  before the fix.
- Pillow 11.3.0 was installed into a temporary Python 3.9.6 environment. All 17 tests
  passed: the 10 existing downloader tests and 7 new sheet tests. Without Pillow, the
  sheet tests explicitly skip rather than breaking the stdlib-only downloader suite.
- A visual smoke check used five temporary crops from the committed example sheet,
  with sparse IDs and one temporary null visibility value. The sheet was regenerated
  with installed fonts disabled and visually inspected for labels, tile order, and row
  wrapping. These were test fixtures; the committed example and GT were not modified.

### Limits

The visual check reused existing thumbnails; Blender scenes and model evaluations were
not rerun. Missing-system-font behavior was simulated locally, not tested on separate
Linux and Windows machines. Font choice can change label appearance across platforms.
Team review of this contribution is not recorded in this entry.

## 2026-11-15 — Run maintenance regressions in GitHub Actions

### Contribution and scope

The user requested another peripheral contribution. Codex added a workflow that runs
the existing downloader and sheet tests on Linux, macOS, and Windows with Python 3.11.
It runs on PRs targeting `main`, pushes to `main` and `codex/**`, and manual dispatch.
It has read-only repository permissions and a ten-minute timeout per job. Repeated
runs on the same ref cancel older in-progress runs.

`requirements-test.txt` pins Pillow 11.3.0, and both READMEs document how to run the
same test suite locally. No production scripts, datasets, rendering code, or evaluation
logic were changed. One existing test's expected path now uses the native OS separator,
as described below. The workflow does not make checks mandatory
or merge PRs; those remain repository-owner decisions.

### Verification and failure analysis

- Codex inspected the merged main branch and confirmed the repository had no existing
  GitHub Actions workflows before adding this one.
- The sheet tests intentionally skip when Pillow is unavailable. A successful unittest
  exit alone could therefore conceal missing image tests. CI installs the pinned
  dependency and checks that `Image` and `ImageFont` import before running the suite.
- A fresh temporary virtual environment followed the documented pip command. All 17
  tests passed locally with Python 3.9.6 and Pillow 11.3.0, with no skipped tests.
- The workflow passed actionlint 1.7.12. The linter archive was checked against its
  published SHA-256 before use. Official `actions/checkout` and `actions/setup-python`
  v6 commit references were read from GitHub and pinned in the workflow.
- Live cross-platform results are recorded in GitHub Actions for the pushed commit;
  local tests and workflow linting alone do not establish those results.
- The [first CI run](https://github.com/Xiucheng-Zhang/CV_LEGO_project/actions/runs/43778521706)
  passed on Linux and macOS but exposed a Windows-only mistake in the earlier
  agent-authored download-discovery test: its expected metadata hardcoded `/`, while
  `os.path.relpath` correctly returned Windows separators. The test now constructs the
  expected path with `Path`, retaining the exact URL, byte count, and downloaded-content
  checks. No downloader behavior was changed to make this test pass.

The test bodies use temporary fixtures and mocked downloads. CI setup needs network
access to fetch actions, Python, and Pillow, but tests do not download the LEGO dataset
or call model APIs. This contribution automates maintenance checks; it does not add
scientific evidence for the project's model-performance claims.
