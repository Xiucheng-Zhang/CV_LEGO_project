import sys
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent.parent.parent / "data"
LV = ["three_quarters", "half", "quarter", "eighth"]
files = sys.argv[2].split(",")
view = sys.argv[3] if len(sys.argv) > 3 else "0"
mode = sys.argv[1]
W, H = 320, 240
if mode == "levels":
    cols = [("orig", None)] + [("pilot30_base_1", lv) for lv in LV]
else:
    cols = [("orig", None)] + [(t, lv) for lv in ("quarter", "eighth") for t in ("pilot30_base_1", "pilot30_claude", "pilot30_deepseek_t20")]
sheet = Image.new("RGB", (W * len(cols), H * len(files)), "white")
for r, f in enumerate(files):
    for c, (t, lv) in enumerate(cols):
        p = D / "features" / f / "views" / f"{view}.png" if t == "orig" else D / "budget_runs" / t / f / lv / "views" / f"{view}.png"
        if p.exists():
            sheet.paste(Image.open(p).convert("RGB").resize((W, H)), (c * W, r * H))
sheet.save(sys.argv[4])
