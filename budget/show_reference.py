"""One picture per original: the original and its reference picture at each part limit, in one view, side by side.
For looking at what reference.py does; no model is called.

    ../.venv-brick/bin/python show_reference.py 6695-1=left 41616-1 21011-1 [--levels half,quarter,eighth]

`NAME=VIEW` picks the view shown (top, front, back, left, right; front if not given).
Writes data/budget_runs/reference/show_<original>.png.
"""

import argparse

from PIL import Image, ImageDraw

import reference as R
import task as T
from pictures import font, tile

LEVEL_NAMES = {"three_quarters": "四分之三", "half": "二分之一", "quarter": "四分之一", "eighth": "八分之一"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("originals", nargs="+")
    ap.add_argument("--levels", default="half,quarter,eighth")
    a = ap.parse_args()
    levels = a.levels.split(",")
    out = T.DATA / "budget_runs" / "reference"
    out.mkdir(parents=True, exist_ok=True)
    big, small = font(20), font(15)
    width, pad, top = 400, 16, 56
    for item in a.originals:
        name, _, view = item.partition("=")
        view = view or "front"
        f = T.facts(name)
        got = R.merge(T.original(name) / "model.mpd", [f["limits"][lv] for lv in levels])
        columns = [(tile(*got["original"][view], width), f"原作\n{f['n']} 个零件")]
        for lv in levels:
            level = got["levels"][f["limits"][lv]]
            columns.append((tile(*level["views"][view], width),
                            f"{LEVEL_NAMES.get(lv, lv)}（上限 {f['limits'][lv]}）\n{len(level['boxes'])} 个方块"))
        height = max(t.height for t, _ in columns)
        sheet = Image.new("RGB", (pad + len(columns) * (width + pad), top + height + 60), "white")
        draw = ImageDraw.Draw(sheet)
        draw.text((pad, 14), f"参考图：{f['name']}", fill="black", font=big)
        for i, (t, label) in enumerate(columns):
            x = pad + i * (width + pad)
            sheet.paste(t, (x, top + (height - t.height) // 2))
            draw.multiline_text((x, top + height + 6), label, fill="black", font=small, spacing=3)
        sheet.save(out / f"show_{name}.png")
        print(out / f"show_{name}.png", sheet.size, flush=True)


if __name__ == "__main__":
    main()
