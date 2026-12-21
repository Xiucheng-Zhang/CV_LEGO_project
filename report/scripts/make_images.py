"""The data files of the report's plots and one picture (the wing). No model call.
The pictures of models are made by studio.py.

    ../../.venv-brick/bin/python make_images.py     (after stats.py)
"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "figures"
D = HERE.parent.parent / "data"
PRE = HERE.parent.parent / "pre" / "assets"
LV = ["three_quarters", "half", "quarter", "eighth"]

# figure 2: the wing of the Street Speeder (the deck's picture, its card colour made white). The deck is not in the
# repository; without it the picture already in figures/ is kept.
if (PRE / "tied_wing.png").exists():
    im = Image.open(PRE / "tied_wing.png").convert("RGB")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            if abs(r - 251) < 6 and abs(g - 250) < 6 and abs(b - 246) < 8:
                px[x, y] = (255, 255, 255)
    im.save(OUT / "speeder_wing.png")

# data of the plots
S = json.load(open(OUT / "stats.json"))
X = {"three_quarters": 1, "half": 2, "quarter": 3, "eighth": 4}
with open(OUT / "curve.dat", "w") as fh:
    fh.write("x gpt gpt_lo gpt_hi claude claude_lo claude_hi deepseek deepseek_lo deepseek_hi\n")
    for lv in LV:
        g = S["gpt_mean"][lv]; c = S["tags"]["claude"]["levels"][lv]; d = S["tags"]["deepseek"]["levels"][lv]
        row = [X[lv], g["score"], g["score"] - g["lo"], g["hi"] - g["score"], c["score"], c["score"] - c["lo"], c["hi"] - c["score"],
               d["score"], d["score"] - d["lo"], d["hi"] - d["score"]]
        fh.write(" ".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in row) + "\n")
sc = json.load(open(OUT / "scores.json"))
files = sorted(sc["gpt1|eighth"])
with open(OUT / "originals.dat", "w") as fh:
    fh.write("x " + " ".join(f"o{i}" for i in range(len(files))) + "\n")
    for lv in LV:
        fh.write(str(X[lv]) + " " + " ".join(f"{(sc[f'gpt1|{lv}'][f] + sc[f'gpt2|{lv}'][f]) / 2:.4f}" for f in files) + "\n")
for name in ("area", "place"):
    t = S["thirds"][f"gpt1|{name}"]["kept"]
    with open(OUT / f"thirds_{name}.dat", "w") as fh:
        fh.write("x low mid high\n")
        for lv, row in zip(LV, t):
            fh.write(f"{X[lv]} " + " ".join(f"{v:.4f}" for v in row) + "\n")
print("ok", len(list(OUT.glob("*.jpg"))), "pictures")
