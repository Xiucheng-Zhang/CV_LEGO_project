"""One page that puts a new set of runs next to the earlier ones: numbers on top, pictures below.

    ../.venv-brick/bin/python night_report.py --new pilot30_plan_1 [pilot30_plan_2] --name report_plan

Writes data/budget_runs/<name>/index.html. Calls no model: it reads the feature answers (features.py), the pairwise
answers (pairs.py) and the pictures (features.py views).
"""

import argparse
import html
import itertools
import json
import re
from pathlib import Path

from PIL import Image

import features as F
import features_compare as C

BASE = ["pilot30_base_1", "pilot30_base_2"]
REF = ["pilot30_ref_1", "pilot30_ref_2"]
LEVELS = ["three_quarters", "half", "quarter", "eighth"]
LV = {"three_quarters": "3/4", "half": "1/2", "quarter": "1/4", "eighth": "1/8"}

CSS = """
body { font: 15px/1.5 -apple-system, "PingFang SC", sans-serif; color: #1c1c1c; background: #f6f5f2; margin: 0; padding: 24px 28px 80px; }
h1 { font-size: 22px; margin: 0 0 6px; } h2 { font-size: 18px; margin: 36px 0 6px; } h3 { font-size: 15px; margin: 26px 0 4px; }
p { max-width: 980px; margin: 4px 0; } .note { color: #555; }
table { border-collapse: collapse; background: #fff; margin: 10px 0; }
th, td { border: 1px solid #dcd9d2; padding: 5px 10px; text-align: center; }
th { background: #efede8; font-weight: 600; } td.l, th.l { text-align: left; }
.up { color: #1d6b24; font-weight: 600; } .down { color: #a3271c; font-weight: 600; }
.grid td { padding: 3px; vertical-align: top; } .grid img { width: 200px; display: block; cursor: zoom-in; background: #dfe3e8; }
.grid .s { font-size: 12px; color: #444; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center; justify-content: center; cursor: zoom-out; }
#zoom img { max-width: 97vw; max-height: 97vh; }
"""
JS = """
const z = document.getElementById('zoom');
document.querySelectorAll('.grid img').forEach(i => i.onclick = () => { z.firstElementChild.src = i.dataset.big; z.style.display = 'flex'; });
z.onclick = () => z.style.display = 'none';
"""


def mean(v):
    return sum(v) / len(v) if v else None


def group(scores: dict, tags: list, f: str, lv: str):
    v = [scores[t][(f, lv)] for t in tags if (f, lv) in scores[t]]
    return mean(v) if len(v) == len(tags) else None


def diff_row(scores, a_tags, b_tags, files, lv):
    pairs = [(group(scores, a_tags, f, lv), group(scores, b_tags, f, lv)) for f in files]
    pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
    if not pairs:
        return None
    d = [y - x for x, y in pairs]
    lo, hi = C.interval(d)
    return {"n": len(d), "a": mean([x for x, _ in pairs]), "b": mean([y for _, y in pairs]), "d": mean(d), "lo": lo,
            "hi": hi, "up": sum(v > 1e-9 for v in d), "down": sum(v < -1e-9 for v in d)}


def pair_counts(t1: str, t2: str, lv: str, files: list):
    """Originals on which t1 wins both orders / t2 wins both / the orders disagree."""
    out = [0, 0, 0]
    for f in files:
        won = []
        for x, y in (((t1, lv), (t2, lv)), ((t2, lv), (t1, lv))):
            p = F.RUNS / "pairs" / f / f"{x[0]}.{x[1]}__{y[0]}.{y[1]}" / "answer.json"
            if p.exists():
                won.append(json.load(open(p))["winner"][0])
        if len(won) == 2:
            out[0 if won == [t1, t1] else 1 if won == [t2, t2] else 2] += 1
    return out


KINDS = [("part", "有没有这个部分"), ("colour", "颜色"), ("count", "数量"), ("size", "和别的部分比大小"), ("other", "其他（形状、位置等）")]
SIZE = r"\b(than|as \w+ as|half|twice|third|quarter|times)\b"
COUNT = r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|pair|pairs|both|each|\d+)\b"
COLOUR = (r"\b(red|blue|green|yellow|white|black|gr[ae]y|brown|tan|orange|pink|purple|dark|light|golden?|silver|"
          r"transparent|clear|beige|lime|azure|teal)\b")


def kind(line: dict) -> str:
    """A rough sorting of a line by its words, for the table only."""
    t = line["text"].lower()
    if line["of"] is None:
        return "part"
    return "size" if re.search(SIZE, t) else "count" if re.search(COUNT, t) else "colour" if re.search(COLOUR, t) else "other"


def by_line(old: list, new: list, files: list, lv: str) -> tuple:
    """Per kind of line: [lines, share kept in `old`, share kept in `new`]; and what `new` does with the lines that
    every run of `old` lost."""
    stat = {k: [0, 0.0, 0.0] for k, _ in KINDS}
    lost, back = 0, 0
    for f in files:
        lines = F.read_list(f)["lines"]

        def load(t):
            p = F.design_dir(t, f, lv) / "features" / "answers.json"
            return F.kept(lines, json.load(open(p))["answers"]) if p.exists() else None
        o, n = [load(t) for t in old], [load(t) for t in new]
        if any(x is None for x in o + n):
            continue
        for x in lines:
            a, b = mean([v[x["id"]] for v in o]), mean([v[x["id"]] for v in n])
            st = stat[kind(x)]
            st[0], st[1], st[2] = st[0] + 1, st[1] + a, st[2] + b
            if a == 0:
                lost, back = lost + 1, back + (b >= 0.5)
    return stat, lost, back


def thumb(src: Path, out: Path, key: str) -> tuple:
    small, big = out / "img" / f"{key}.jpg", out / "img" / f"{key}_big.jpg"
    if not small.exists():
        small.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(src).convert("RGB")
        im.resize((400, 300)).save(small, quality=82)
        im.save(big, quality=86)
    return f"img/{key}.jpg", f"img/{key}_big.jpg"


def effort(tag: str) -> dict:
    rows = [json.load(open(p)) for p in (F.RUNS / tag).glob("*/*/result.json")]
    ag = [r["agent"] for r in rows if r.get("agent")]
    med = lambda v: sorted(v)[len(v) // 2] if v else None
    return {"runs": len(rows), "legal": sum(bool((r.get("judge") or {}).get("ok")) for r in rows),
            "at_limit": sum((r.get("judge") or {}).get("pieces") == r.get("limit") for r in rows),
            "minutes": med([a["seconds"] / 60 for a in ag]), "validates": med([a.get("validates", 0) for a in ag]),
            "renders": med([a.get("renders", 0) for a in ag]),
            "tokens": med([(a.get("usage") or {}).get("input_tokens", 0) / 1000 for a in ag])}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--new", nargs="+", required=True)
    ap.add_argument("--name", default="report_plan")
    ap.add_argument("--label", default="新流程")
    ap.add_argument("--notes", default="", help="a file of HTML put under the title: the summary in words")
    a = ap.parse_args()
    out = F.RUNS / a.name
    out.mkdir(parents=True, exist_ok=True)
    tags = BASE + REF + a.new
    scores = {t: C.scores(t, "", {}) for t in tags}
    files = sorted({f for (f, _) in scores[a.new[0]]})
    names = {"pilot30_base_1": "不带参考图 第1遍", "pilot30_base_2": "不带参考图 第2遍", "pilot30_ref_1": "带参考图 第1遍",
             "pilot30_ref_2": "带参考图 第2遍"}
    names.update({t: f"{a.label} 第{k}遍" for k, t in enumerate(a.new, 1)})
    h = [f"<h1>{html.escape(a.label)}（先描述、再决定、再搭、再对照）：30 个原作的结果</h1>",
         '<p class="note">本页不调用模型，只汇总已有的答案和图。特征清单尚未经人过一遍。</p>']
    if a.notes and Path(a.notes).exists():
        h.append(Path(a.notes).read_text())

    h.append("<h2>一、原作的特征保住了多少</h2><table><tr><th class='l'>组</th>" + "".join(f"<th>{LV[lv]}</th>" for lv in LEVELS) + "</tr>")
    for t in tags:
        cells = []
        for lv in LEVELS:
            v = [x for (f, l), x in scores[t].items() if l == lv]
            cells.append(f"<td>{mean(v):.3f}<span class='note'> ({len(v)})</span></td>" if v else "<td>-</td>")
        h.append(f"<tr><td class='l'>{names[t]}</td>{''.join(cells)}</tr>")
    h.append("</table><p class='note'>括号里是原作个数。分数 = 清单里答「是」并且它所属的上一层也答「是」的条数 ÷ 总条数。</p>")

    def diff_table(title, a_tags, b_tags):
        h.append(f"<h3>{title}</h3><table><tr><th>档位</th><th>原作数</th><th>前者</th><th>后者</th><th>差</th><th>95% 范围</th>"
                 "<th>后者高 / 前者高</th></tr>")
        for lv in LEVELS:
            r = diff_row(scores, a_tags, b_tags, files, lv)
            if r:
                cls = "up" if r["lo"] > 0 else "down" if r["hi"] < 0 else ""
                h.append(f"<tr><td>{LV[lv]}</td><td>{r['n']}</td><td>{r['a']:.3f}</td><td>{r['b']:.3f}</td>"
                         f"<td class='{cls}'>{r['d']:+.3f}</td><td>{r['lo']:+.3f} 到 {r['hi']:+.3f}</td><td>{r['up']} / {r['down']}</td></tr>")
        h.append("</table>")

    diff_table("新流程 对 不带参考图", BASE, a.new)
    diff_table("新流程 对 带参考图", REF, a.new)
    diff_table("带参考图 对 不带参考图（昨晚的结果，作对照）", BASE, REF)
    h.append("<p class='note'>每个原作在一组里的分取该组各遍的平均。范围是对原作重抽样得到的；整段在零的一侧时差值标色。</p>")

    old = BASE + REF
    h.append("<h3>提高来自哪一类特征</h3><p class='note'>「之前」是不带参考图和带参考图共四遍的平均。每格：之前 → 新流程（条数）。"
             "分类是按清单用词粗分的，只用于这张表。</p><table><tr><th class='l'>特征种类</th>"
             + "".join(f"<th>{LV[lv]}</th>" for lv in LEVELS) + "</tr>")
    per = {lv: by_line(old, a.new, files, lv) for lv in LEVELS}
    for k, label in KINDS:
        cells = []
        for lv in LEVELS:
            n, o, w = per[lv][0][k]
            cells.append(f"<td>{o / n:.2f} → {w / n:.2f}<span class='note'> ({n})</span></td>" if n else "<td>-</td>")
        h.append(f"<tr><td class='l'>{label}</td>{''.join(cells)}</tr>")
    h.append("<tr><td class='l'>之前四遍都丢掉的条目里，新流程保住的</td>"
             + "".join(f"<td>{per[lv][2]} / {per[lv][1]}</td>" for lv in LEVELS) + "</tr></table>")

    h.append("<h2>二、两两比较：哪个更像原作</h2><p class='note'>评判模型看原作和两个设计，正反顺序各问一次。"
             "下表是原作个数：后者两次都赢 / 前者两次都赢 / 两次不一致。</p><table><tr><th class='l'>比较</th>"
             + "".join(f"<th>{LV[lv]}</th>" for lv in LEVELS) + "</tr>")
    for t1, t2 in [(b, n) for n in a.new for b in BASE] + [(BASE[0], BASE[1])] + list(itertools.combinations(a.new, 2)):
        cells = []
        for lv in LEVELS:
            c = pair_counts(t1, t2, lv, files)
            cells.append(f"<td>{c[1]} / {c[0]} / {c[2]}</td>" if sum(c) else "<td>-</td>")
        h.append(f"<tr><td class='l'>{names[t1]} → {names[t2]}</td>{''.join(cells)}</tr>")
    h.append("</table>")

    h.append("<h2>三、花了多少功夫</h2><table><tr><th class='l'>组</th><th>运行数</th><th>合法</th><th>用满上限</th><th>用时中位数（分）</th>"
             "<th>检查次数</th><th>出图次数</th><th>输入 token（千）</th></tr>")
    for t in tags:
        e = effort(t)
        h.append(f"<tr><td class='l'>{names[t]}</td><td>{e['runs']}</td><td>{e['legal']}</td><td>{e['at_limit']}</td>"
                 f"<td>{e['minutes']:.1f}</td><td>{e['validates']}</td><td>{e['renders']}</td><td>{e['tokens']:.0f}</td></tr>")
    h.append("</table>")

    h.append("<h2>四、逐个原作看图</h2><p class='note'>每行一组，每列一档；图下是特征分。点图放大。</p>")
    show = [BASE[0], REF[0]] + a.new[:1]
    for f in files:
        info = json.load(open(F.T.DATA / "originals" / f / "final.json"))
        o_small, o_big = thumb(F.ORIGINAL_VIEWS / f / "views" / "0.png", out, f"{f}_orig")
        rows = [f"<h3>{html.escape(info['name'])}（{f}，{info['n']} 个零件）</h3><table class='grid'><tr><th></th><th>原作</th>"
                + "".join(f"<th>{LV[lv]}</th>" for lv in LEVELS) + "</tr>"]
        for k, t in enumerate(show):
            cells = [f"<td><img src='{o_small}' data-big='{o_big}'></td>" if k == 0 else "<td></td>"]
            for lv in LEVELS:
                src = F.design_dir(t, f, lv) / "views" / "0.png"
                if src.exists():
                    s, b = thumb(src, out, f"{f}_{t}_{lv}")
                    sc = scores[t].get((f, lv))
                    cells.append(f"<td><img src='{s}' data-big='{b}'><div class='s'>{'' if sc is None else f'{sc:.2f}'}</div></td>")
                else:
                    cells.append("<td>-</td>")
            rows.append(f"<tr><td class='l'>{names[t]}</td>{''.join(cells)}</tr>")
        h.append("".join(rows) + "</table>")
    (out / "index.html").write_text(f"<!doctype html><html lang='zh'><head><meta charset='utf-8'><title>{html.escape(a.label)}</title>"
                                    f"<style>{CSS}</style></head><body>{''.join(h)}<div id='zoom'><img alt=''></div><script>{JS}</script></body></html>")
    print("wrote", out / "index.html", "for", len(files), "originals")


if __name__ == "__main__":
    main()
