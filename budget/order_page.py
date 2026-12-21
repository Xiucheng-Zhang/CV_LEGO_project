"""A page to read the result of order.py: per original one table, a row per line of its feature list.

    ../.venv-brick/bin/python order_page.py [TAG]        default pilot30_base_1

Writes data/budget_runs/report_order/<TAG>.html, with its pictures inside the file. Calls no model.

A row shows the line, its four numbers (place in the description, and area / away / contrast of its pieces, see
ground.py), and at which of the four budgets it is lost. The head of the page has the correlations order.py prints.
"""
import base64
import csv
import html
import io
import json
import sys
from pathlib import Path

from PIL import Image

import order as O

DATA = O.DATA
IMG = DATA / "budget_runs" / "report_plan" / "img"
OUT = DATA / "budget_runs" / "report_order"
NUMBERS = [("place", "描述位置"), ("area", "面积"), ("away", "离中心"), ("contrast", "色差")]

CSS = """
:root { --ink:#1d2227; --soft:#5a636b; --line:#dfe2e5; --bg:#f6f7f8; --paper:#ffffff; --lost:#b3382c; --kept:#c9ced3; --bar:#4d6a85; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.55 -apple-system, "PingFang SC", "Helvetica Neue", Arial, sans-serif; }
main { max-width:1180px; margin:0 auto; padding:36px 28px 80px; }
h1 { font-size:26px; margin:0 0 6px; letter-spacing:-0.01em; }
h2 { font-size:19px; margin:0; }
p { margin:6px 0; max-width:72ch; }
.note { color:var(--soft); }
section { background:var(--paper); border:1px solid var(--line); border-radius:10px; padding:22px 24px; margin-top:22px; }
table { border-collapse:collapse; width:100%; font-variant-numeric:tabular-nums; }
th { text-align:left; font-weight:600; font-size:13px; color:var(--soft); padding:6px 8px; border-bottom:1px solid var(--line); white-space:nowrap; }
td { padding:5px 8px; border-bottom:1px solid #eef0f2; vertical-align:middle; }
tr:last-child td { border-bottom:0; }
td.num, th.num { text-align:right; }
td.id { color:var(--soft); width:52px; }
td.text.d1 { padding-left:26px; } td.text.d2 { padding-left:44px; } td.text.d3 { padding-left:62px; }
.bar { display:inline-block; height:9px; background:var(--bar); border-radius:2px; vertical-align:middle; margin-right:6px; }
td.cell, th.cell { text-align:center; width:46px; }
.k, .l { display:inline-block; width:18px; height:18px; border-radius:4px; vertical-align:middle; }
.k { background:var(--kept); } .l { background:var(--lost); }
.first .l { outline:2px solid var(--ink); outline-offset:1px; }
.pics { display:grid; grid-template-columns:repeat(5, 1fr); gap:10px; margin:14px 0 16px; }
.pics figure { margin:0; } .pics img { width:100%; display:block; border-radius:6px; background:#111; }
.pics figcaption { font-size:13px; color:var(--soft); margin-top:4px; }
.pics figcaption b { color:var(--ink); }
.sum td, .sum th { padding:7px 10px; }
.legend span { margin-right:18px; white-space:nowrap; }
nav { margin-top:10px; font-size:13px; line-height:2; }
nav a { color:var(--bar); text-decoration:none; margin-right:14px; white-space:nowrap; }
nav a:hover { text-decoration:underline; }
.head { display:flex; justify-content:space-between; align-items:baseline; gap:16px; flex-wrap:wrap; }
"""


def picture(path: Path, width: int = 300) -> str:
    im = Image.open(path).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def corr(per: dict, p: str, q: str) -> tuple:
    """(over all lines, mean inside the originals)"""
    rows = [r for f in per for r in per[f] if r[p] is not None and r[q] is not None]
    inside = []
    for f in per:
        both = [r for r in per[f] if r[p] is not None and r[q] is not None]
        s = O.spearman([r[p] for r in both], [r[q] for r in both])
        if s is not None:
            inside.append(s)
    return O.spearman([r[p] for r in rows], [r[q] for r in rows]), sum(inside) / len(inside)


def num(v, digits=2) -> str:
    return "–" if v is None else f"{v:.{digits}f}"


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else "pilot30_base_1"
    files = [ln.strip() for ln in open(DATA / "pilot30.txt") if ln.strip()]
    names = {r["file"]: r for r in csv.DictReader(open(DATA / "originals_final.csv"))}
    per = {f: rows for f in files if (rows := O.load(tag, f, False))}
    rows = [r for f in per for r in per[f]]

    out = [f"<!doctype html><html lang='zh'><meta charset='utf-8'><title>特征丢失顺序 · {tag}</title><style>{CSS}</style><main>"]
    out.append(f"<h1>特征丢失顺序</h1><p class='note'>运行 {html.escape(tag)}：{len(per)} 个原作，{len(rows)} 条特征。"
               "每个原作一张表，一行是清单里的一条特征，按描述的顺序排。</p>")

    # ---- the summary
    out.append("<section><h2>四个数和丢失顺序的关系</h2>"
               "<p>每条特征有一个“撑到第几档”：在 3/4 就丢是 0，到 1/8 才丢是 3，一直没丢是 4。"
               "下表是它和四个数的 Spearman 相关。正数表示这个数越大撑得越久，负数表示越大越早丢。</p>"
               "<table class='sum'><tr><th>因素</th><th>怎么算的</th><th class='num'>所有特征放一起</th><th class='num'>每个原作内部，再平均</th></tr>")
    how = {"place": "这条特征在清单里排第几，0 是第一条，1 是最后一条",
           "area": "它的零件在设计时看到的 4 张视图里露出的像素 ÷ 整个模型的像素",
           "away": "它的零件到模型中心的平均距离 ÷ 中心到最远角的距离",
           "contrast": "它的主色与图上紧挨着它一圈零件的颜色距离"}
    c = {n: corr(per, "stays", n) for n, _ in NUMBERS}
    for n, zh in sorted(NUMBERS, key=lambda x: -abs(c[x[0]][1])):
        out.append(f"<tr><td><b>{zh}</b></td><td class='note'>{how[n]}</td><td class='num'>{c[n][0]:+.2f}</td><td class='num'>{c[n][1]:+.2f}</td></tr>")
    out.append("</table>")
    pa = corr(per, "place", "area")[0]
    sa, sp = c["area"][0], c["place"][0]
    held_a = (sa - sp * pa) / ((1 - sp ** 2) * (1 - pa ** 2)) ** 0.5
    held_p = (sp - sa * pa) / ((1 - sa ** 2) * (1 - pa ** 2)) ** 0.5
    out.append(f"<p>描述位置和面积本身相关 {pa:+.2f}（先说的更大）。去掉描述位置的影响后，面积还有 {held_a:+.2f}；"
               f"去掉面积的影响后，描述位置还有 {held_p:+.2f}。</p>")
    out.append("<table class='sum'><tr><th>到这一档为止</th>" + "".join(f"<th class='num'>{n}</th>" for n in O.NAMES) + "</tr>")
    out.append("<tr><td>已丢的特征数</td>" + "".join(f"<td class='num'>{sum(r['lost'][k] for r in rows)}</td>" for k in range(4)) + "</tr>")
    for n, zh in NUMBERS:
        have = [r for r in rows if r[n] is not None]
        cells = ""
        for k in range(4):
            lost, kept = [r[n] for r in have if r["lost"][k]], [r[n] for r in have if not r["lost"][k]]
            cells += f"<td class='num'>{sum(lost) / len(lost):.2f} / {sum(kept) / len(kept):.2f}</td>"
        out.append(f"<tr><td>{zh}的平均：已丢 / 还在</td>{cells}</tr>")
    out.append("</table>")
    out.append("<p class='note'>没有人检查过特征和零件的对应；清单和评判也都是模型做的。</p></section>")

    out.append("<section><h2>怎么读下面的表</h2><p class='legend'><span><i class='k'></i> 这一档还在</span>"
               "<span><i class='l'></i> 这一档已经丢了（丢了就一直算丢）</span>"
               "<span class='first'><i class='l'></i> 第一次丢是在这一档</span></p>"
               "<p class='note'>“–” 表示这条特征没有对到零件。缩进的行是上一行那个部件的细节，和它用同一组零件时三个数相同。</p><nav>"
               + " ".join(f"<a href='#{html.escape(f)}'>{html.escape(names[f]['name'])}</a>" for f in per) + "</nav></section>")

    # ---- one table per original
    for f in per:
        r = per[f]
        info = names[f]
        gone = sum(x["lost"][3] for x in r)
        out.append(f"<section id='{html.escape(f)}'><div class='head'><h2>{html.escape(info['name'])}</h2>"
                   f"<span class='note'>{html.escape(f)} · {info['n_orig']} 块 · {len(r)} 条特征，到 1/8 丢了 {gone} 条</span></div><div class='pics'>")
        out.append(f"<figure><img src='{picture(IMG / f'{f}_orig_big.jpg')}' alt='original'><figcaption><b>原作</b> {info['n_orig']} 块</figcaption></figure>")
        for k, lv in enumerate(O.LEVELS):
            limit = json.load(open(DATA / "budget_runs" / tag / f / lv / "result.json"))["limit"]
            p = IMG / f"{f}_{tag}_{lv}_big.jpg"
            src = picture(p) if p.exists() else ""
            out.append(f"<figure><img src='{src}' alt='{O.NAMES[k]}'><figcaption><b>{O.NAMES[k]}</b> {limit} 块，"
                       f"丢了 {sum(x['lost'][k] for x in r)} 条</figcaption></figure>")
        out.append("</div><table><tr><th></th><th>特征</th><th class='num'>描述位置</th><th>面积</th><th class='num'>离中心</th><th class='num'>色差</th>"
                   + "".join(f"<th class='cell'>{n}</th>" for n in O.NAMES) + "</tr>")
        for x in r:
            depth = min(3, x["id"].count("."))
            bar = "" if x["area"] is None else f"<i class='bar' style='width:{max(1, round(70 * x['area']))}px'></i>"
            cells = "".join(f"<td class='cell{' first' if x['stays'] == k else ''}'><i class='{'l' if x['lost'][k] else 'k'}'></i></td>" for k in range(4))
            out.append(f"<tr><td class='id'>{x['id']}</td><td class='text d{depth}'>{html.escape(x['text'])}</td><td class='num'>{x['place']:.2f}</td>"
                       f"<td>{bar}{num(x['area'], 3)}</td><td class='num'>{num(x['away'])}</td><td class='num'>{num(x['contrast'])}</td>{cells}</tr>")
        out.append("</table></section>")
    out.append("</main></html>")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{tag}.html").write_text("\n".join(out))
    print(OUT / f"{tag}.html", round((OUT / f"{tag}.html").stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
