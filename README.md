# CV_LEGO_project

NYU CV (Fall 2026) team project. Research question: can video / vision-language models track the **structured hidden
state** of an assembly — which bricks are buried, what must come before what — rather than just recognise the final
shape? LEGO builds are the probe. The repo currently holds the data pipeline, a rule-based "is this build logical"
metric, and an early synthetic Blender pipeline.

## Layout

| folder | what |
|---|---|
| `lego_omr/` | Data source: LDraw **Official Model Repository** (1,470 official sets as LDraw MPD with official `0 STEP` order). Crawler, inventory, part geometry, dependency-structure metric, and the selected model list. See `lego_omr/README.md`. |
| `synth/` | Earlier synthetic pipeline: procedural interlocking "gatehouse" built in Blender with per-step visibility / occlusion ground truth, fly-in video, and a Gemini evaluation script. `example_gatehouse/` has one GT file and the step sheet. See [utility usage and dependencies](synth/README.md). |
| `docs/` | Proposal (en/zh) and the method-design note for video → instruction manual (inventory-constrained order recovery). |

## Status (2026-10-29)

- OMR crawled: 1,470 sets / 1,836 model files (not in git, 363 MB; `fetch_omr.py` re-downloads them).
- Filter 1 (instruction quality: STEP in every ≥4-part submodel, ≤8 parts/step, 30–1500 parts) → `lego_omr/data/candidates.csv`, 462 files.
- Filter 2 (structural logic from part bounding boxes: support, slot, bridging, cover-lock, precedence DAG) → `lego_omr/data/selected.csv`, **116 files / 90 sets**.
- Known gap: only stud connections are modelled, so Technic pin/axle and SNOT-heavy builds are excluded for now.

## Reproduce

```bash
cd lego_omr
python3 -I setup_ldraw.py      # LDraw parts library (~146 MB download)
python3 -I fetch_omr.py        # all OMR models (~360 MB, resumable)
python3 -I parse_omr.py        # -> data/inventory.csv, data/summary.md
python3 -I deps_omr.py --candidates   # -> data/dependency_metrics.csv
python3 -I deps_omr.py --model data/mpd/345-1/345-1.mpd --verbose   # per-part relations of one model
```
The `lego_omr/` scripts are stdlib-only Python 3. The Blender scripts in `synth/` run with
`blender -b -P <script> -- --out <dir>`. Step sheets require Pillow; `eval_gemini.py` requires
`google-genai` and `GEMINI_API_KEY`. See [synth/README.md](synth/README.md) for commands and
which example artifacts are included in the repository.

## Regression checks

From the repository root, use an environment with the test dependencies installed:

```bash
python -m pip install -r requirements-test.txt
python -B -m unittest discover -s tests -v
```

Use a virtual environment if these packages should be isolated from your existing setup.
The tests use temporary fixtures and mocked downloads, so they need no Blender, LDraw
data, or model API credentials. Installing dependencies requires network access; the
tests themselves are offline. Without Pillow, the seven sheet tests are skipped; CI
explicitly checks the image dependency so those tests cannot be silently skipped.

GitHub Actions runs the suite on Linux, macOS, and Windows with Python 3.11 for PRs to
`main`, pushes to `main` and `codex/**`, and manual runs. Check the **Actions** tab or a
PR's checks before merging. This workflow does not automatically merge changes or make
the checks required; branch protection remains a repository-owner setting. These are
maintenance regressions, not validation of the research metrics or model quality.

## Data licences
OMR models and the LDraw parts library are CCAL 2.0 / CC BY 4.0 (see the `!LICENSE` line in each file). The derived
CSV/JSON files in `lego_omr/data/` are ours.
