# Tried and not used

Earlier versions of the method, kept as they were when their runs were made. They are a record, not part of the
current code, and are not maintained. To run one:

```bash
cd budget/tried
PYTHONPATH=.. ../../.venv-brick/bin/python parts_boxes.py 6695-1
```

| File | What it did | Runs | Why it was dropped |
| --- | --- | --- | --- |
| `coarse.py`, `agent_tools_grid/compare`, `compare_runs.py` | Shrank the original onto a coarse grid matched to the part limit; gave the agent the grid and a `compare` command that scored agreement with it | `guided1` | Proportions better at one half, but at one quarter and one eighth the agent gave up wheels and a statue to raise the score. A cell's colour was the majority, which erased thin surfaces. Lesson: give the agent no score to chase |
| `look.py`, `blur_gauss.py`, `blur_kinds.py`, `blur_blocks.py`, `blur_schemes.py`, `blur_merge.py` | Experiments on blurring the look (Gaussian, edge-preserving) and cutting the blurred look into blocks | none (pictures only) | Led to `blocks3d.py` |
| `blocks3d.py` | Smoothed the surface colours keeping edges, then merged them into N one-colour areas | `blocks1`, `blocks2` | Hardly any help. An original has only 8 to 18 colour areas of its own, fewer than the part limit, so merging did nothing. A table with each area's share made the agent drop the helicopter's tail rotor. Lesson: nothing in the material may read as a ranking |
| `parts_merge.py` | Merged whole parts into N one-colour groups by colour alone | none (pictures only) | Same reason: too few colours for the merging to matter |
| `parts_boxes.py` | Merged parts into N boxes; cost = empty volume added + a hand-set weight times the colour loss | `boxes1`, `boxes2` | Replaced by `reference.py`, which prices a merge by what is seen and needs no hand-set weight |
| `parts_views.py` | First version of the current method | `views1` | Rewritten as `../reference.py`; gives the same pictures |
| `shrink.py` | Shrank the original to the size N parts can build and redrew it on the brick grid, with detail-preserving downscaling | none (pictures only) | The pictures are poor: after shrinking by a factor that is not a whole number the model's studs and plates no longer fall on the grid, so cells break up. Only its size rule held up; it is now `measure.size_from_parts` |
| `guides.py` | How each of these was put into a workspace and described in the task text | | For the record |
