# Synthetic build utilities

`build_video.py` and `build_gatehouse.py` render procedural scenes inside Blender.
`make_sheet.py` combines existing step stills for inspection; it does not render scenes,
change ground truth, or run model evaluation. It requires Python and Pillow.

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

## Tests

```bash
uv run --with-requirements requirements-test.txt python -B -m unittest discover -s tests -v
```

These tests use temporary fixtures and mocked downloads. They do not need Blender,
the LDraw library, or model API credentials. Installing Pillow may require network
access, but the tests themselves are offline. With plain Python and no Pillow, the
sheet tests are explicitly skipped while the downloader tests still run. GitHub Actions
installs the pinned test dependency and runs the complete suite on Linux, macOS, and
Windows; see the root README for the equivalent pip command.
