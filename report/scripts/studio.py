"""Pictures of the report in the style of BrickBench's figures: the model alone on white, with its shadow.

    ../../.venv-brick/bin/python studio.py            every picture the report uses (skips those already made)
    ../../.venv-brick/bin/python studio.py --force    render them again

Same renderer, lights and angle (view 0: 35, 32) as the pictures the judge sees; only the grey backdrop is gone.
Blender writes every model twice (render_omr.py --studio): alone on a transparent background, and on a white
ground. The second gives the shadow: ground pixels divided by the colour of the unshadowed ground. No model call.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE.parent / "figures" / "studio"
D = ROOT / "data"
BLENDER = "/Applications/Blender.app/Contents/MacOS/Blender"
LV = ["three_quarters", "half", "quarter", "eighth"]
RES = (1440, 1080)
ANGLE = "35,32"
SHADOW = 0.42       # how much of the rendered shadow is kept (1 = as rendered)
MARGIN = 0.03       # white kept around the model and its shadow, as a share of the larger side


def model_file(tag, f, lv):
    return D / "originals" / f / "final.ldr" if tag is None else D / "budget_runs" / tag / f / lv / "judge" / "model.ldr"


def compose(alone: Path, grounded: Path) -> Image.Image:
    a = np.asarray(Image.open(alone).convert("RGBA")).astype(np.float32) / 255
    g = np.asarray(Image.open(grounded).convert("RGB")).astype(np.float32) / 255
    alpha = a[..., 3:4]
    free = alpha[..., 0] < 0.01
    lit = np.percentile(g[free].reshape(-1, 3), 90, axis=0)          # the ground where no shadow falls
    shade = np.clip(g / lit, 0, 1).min(axis=2, keepdims=True)         # 1 = no shadow
    shade = 1 - SHADOW * (1 - shade)
    back = np.ones_like(g) * shade
    out = a[..., :3] * alpha + back * (1 - alpha)
    # crop to the model and the visible part of its shadow
    seen = (alpha[..., 0] > 0.02) | (shade[..., 0] < 0.97)
    ys, xs = np.where(seen)
    m = int(MARGIN * max(RES))
    y0, y1, x0, x1 = max(ys.min() - m, 0), min(ys.max() + m, g.shape[0]), max(xs.min() - m, 0), min(xs.max() + m, g.shape[1])
    return Image.fromarray((np.clip(out[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8))


def make(name, tag, f, lv, force=False):
    dst = OUT / f"{name}.jpg"
    if dst.exists() and not force:
        return
    src = model_file(tag, f, lv)
    with tempfile.TemporaryDirectory(prefix="studio-") as tmp:
        p = subprocess.run([BLENDER, "-b", "-P", str(ROOT / "render_omr.py"), "--", "--model", str(src), "--out", tmp,
                            "--no-steps", "--no-lines", "--angles", ANGLE, "--studio", "--res", *map(str, RES),
                            "--samples", "32"], capture_output=True, text=True, cwd=ROOT)
        alone, grounded = Path(tmp) / "final" / "angle_0.png", Path(tmp) / "final" / "angle_0_ground.png"
        if not (alone.exists() and grounded.exists()):
            sys.exit(f"{name}: no render\n{p.stdout[-1500:]}\n{p.stderr[-1500:]}")
        im = compose(alone, grounded)
    im.save(dst, quality=92)
    print(name, im.size)


JOBS = []
# teaser: three originals and GPT's redesigns at the four budgets
for key, f in (("gate", "21011-1"), ("speeder", "6743-1"), ("bakery", "40143-1")):
    JOBS.append((f"{key}_orig", None, f, None))
    JOBS += [(f"{key}_gpt_{lv}", "pilot30_base_1", f, lv) for lv in LV]
# three models on the same originals at 1/4 and 1/8
for key, f in (("speeder", "6743-1"), ("hermione", "41616-1"), ("heli", "722-1_Helicopter")):
    JOBS.append((f"{key}_orig", None, f, None))
    for m, tag in (("gpt", "pilot30_base_1"), ("claude", "pilot30_claude"), ("deepseek", "pilot30_deepseek_t20")):
        JOBS += [(f"{key}_{m}_{lv}", tag, f, lv) for lv in ("quarter", "eighth")]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    force = "--force" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for name, tag, f, lv in dict((j[0], j) for j in JOBS).values():
        if not only or name in only:
            make(name, tag, f, lv, force)
