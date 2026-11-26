# 2026-11-25 — Verify shared experiment result files

The user requested another peripheral contribution and authorized uploading and merging
it. The implementation adds `synth/verify_results.py`, usage documentation, and tests.
Work used automated coding assistance, Python, temporary fixtures, Git, and GitHub CLI.
This record supplements `docs/agent_log.md` and does not claim a human code review.

## Change

The report exporter already records source-file sizes and SHA-256 hashes, but teammates
previously needed to compare them manually. The new read-only command checks saved JSON
records against an exported version-1 manifest. It detects same-size content edits,
truncated/missing/unreadable files, and additional JSON entries. It validates manifest
schema, filenames, duplicates, sizes, and hash syntax before checking result files.

Text and JSON outputs distinguish matching inputs (exit 0), differing files (exit 1),
and invalid inputs or access errors (exit 2). Checks are nonrecursive and do not modify
the original results or report. Hashes establish consistency with the supplied manifest,
not scientific validity, manifest authenticity, or correctness of exported CSV/Markdown.
The original model evaluation, scoring, rendering, and data scripts are unchanged.

## Validation

- Twelve new offline tests cover export/verification round trips, relocated invocation,
  same-size edits, truncation, missing/extra files, invalid manifest fields/paths,
  duplicate keys/entries, permissions, and preserved file contents/modification times.
- All 59 repository tests passed locally with Python 3.9.6 and Pillow 11.3.0. Pillow was
  installed in a temporary test environment; the new command has no external dependencies.
- A fresh export of the six committed Gemini records verified successfully. A copied
  result directory also verified from another working directory using `python3 -I -S`.
  Same-size answer edits, deletion, and an extra record in that temporary copy each
  produced the expected mismatch report and exit code 1.
- Original result contents and modification times were unchanged. No model calls,
  renders, or dataset downloads were performed. Generated exports stayed temporary.

These are local test results. The earlier, separate CI contribution is not part of this
change, and no new cross-platform CI result is claimed.
