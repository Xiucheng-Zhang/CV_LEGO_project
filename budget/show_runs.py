"""One clean picture per level: every original in a row, the original first, then one design per set of runs.

    ../.venv-brick/bin/python show_runs.py quarter,eighth pilot1=不加引导 views1=加参考图 [--complete]

Pictures are the Blender renders (view_0) the results page uses. Under each design: legal or not, pieces, minutes,
and the overlap of its outline with the original's (measure.outline_overlap; not a judgement of likeness).
Writes data/budget_runs/<last tag>/show_<level>.png.
With --complete, an original is shown at a level only if every set has a result for it there.
"""

import json
import sys

from PIL import Image, ImageDraw

import measure as M
import task as T
from pictures import font

RUNS = T.DATA / "budget_runs"
NAMES = {"three_quarters": "四分之三", "half": "二分之一", "quarter": "四分之一", "eighth": "八分之一"}


def main():
    complete = "--complete" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--complete"]
    levels = args[0].split(",")
    sets = [a.split("=", 1) for a in args[1:]]
    big, small = font(20), font(14)
    w, h, pad, top = 330, 248, 16, 60
    last = RUNS / sets[-1][0]
    table = {}
    for lv in levels:
        rows = []
        for d in sorted(x for x in last.iterdir() if (x / "facts.json").exists()):
            if complete and not all((RUNS / tag / d.name / lv / "result.json").exists() for tag, _ in sets):
                continue
            f = json.load(open(d / "facts.json"))
            ref = M.outlines(d / "original" / "model.mpd", d / "original" / "outline")
            row = [(f"原作：{f['name']}\n{f['n']} 个零件", RUNS / sets[0][0] / d.name / "renders" / "original" / "final" / "view_0.png")]
            for tag, label in sets:
                r = RUNS / tag / d.name / lv
                if not (r / "result.json").exists():
                    row.append((f"{label}\n没有做", None))
                    continue
                res = json.load(open(r / "result.json"))
                j, ag = res["judge"], res.get("agent") or {}
                over = None
                if (r / "judge" / "ws" / "model.mpd").exists():
                    over = M.outline_overlap(ref, M.outlines(r / "judge" / "ws" / "model.mpd", r / "judge" / "outline"))
                table.setdefault(lv, {}).setdefault(d.name, {})[tag] = {"valid": bool(j.get("ok")), "pieces": j.get("pieces"), "seconds": ag.get("seconds"),
                                                                       "validates": ag.get("validates"), "renders": ag.get("renders"), "outline": over}
                text = f"{label}：{'合法' if j.get('ok') else '不合法'}，{j.get('pieces')} 个零件\n用时 {round((ag.get('seconds') or 0) / 60, 1)} 分钟" + (
                    f"，外轮廓重合 {over:.2f}" if over is not None else "")
                row.append((text, r / "renders" / "final" / "view_0.png"))
            rows.append(row)
        cols = max(len(r) for r in rows)
        sheet = Image.new("RGB", (pad + cols * (w + pad), top + len(rows) * (h + 50 + pad)), "white")
        d = ImageDraw.Draw(sheet)
        d.text((pad, 14), f"{NAMES.get(lv, lv)}档", fill="black", font=big)
        y = top
        for row in rows:
            for i, (text, pic) in enumerate(row):
                x = pad + i * (w + pad)
                if pic is not None and pic.exists():
                    sheet.paste(Image.open(pic).convert("RGB").resize((w, h)), (x, y))
                d.multiline_text((x, y + h + 4), text, fill="black", font=small, spacing=3)
            y += h + 50 + pad
        out = last / f"show_{lv}.png"
        sheet.save(out)
        print(out, sheet.size)
    json.dump(table, open(last / "show.json", "w"), ensure_ascii=False, indent=1)
    for lv in levels:
        for tag, label in sets:
            v = [t[tag] for t in table.get(lv, {}).values() if tag in t]
            if v:
                o = [x["outline"] for x in v if x["outline"] is not None]
                print(NAMES.get(lv, lv), label, "| 合法 %d/%d" % (sum(x["valid"] for x in v), len(v)), "| 外轮廓重合 平均 %.2f" % (sum(o) / len(o)),
                      "| 用时中位数 %.1f 分钟" % (sorted(x["seconds"] or 0 for x in v)[len(v) // 2] / 60),
                      "| 检查次数中位数 %s" % sorted(x["validates"] or 0 for x in v)[len(v) // 2])


if __name__ == "__main__":
    main()
