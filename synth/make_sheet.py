"""Tile the per-step stills into one manual-style sheet with GT labels.  uv run --with pillow python make_sheet.py out_gatehouse"""
import json
import sys
from PIL import Image, ImageDraw, ImageFont

out = sys.argv[1]
g = json.load(open(f"{out}/gt.json"))["steps"]
tw, th, cols = 480, 270, 4
sheet = Image.new("RGB", (tw * cols, th * ((len(g) + cols - 1) // cols)), "white")
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 18)
for s in g:
    x, y = (s["step"] % cols) * tw, (s["step"] // cols) * th
    sheet.paste(Image.open(f"{out}/steps/step_{s['step']:02d}.jpg").resize((tw, th)), (x, y))
    d.rectangle([x, y, x + tw, y + 26], fill="white")
    d.text((x + 6, y + 4), f"{s['step']}: {s['colour']} {s['part']} ({s['role']})  "
           f"vis {s['visible_at_place']:.2f}->{s['visible_at_end']:.2f}", fill="black", font=font)
sheet.save(f"{out}/steps_sheet.jpg", quality=88)
