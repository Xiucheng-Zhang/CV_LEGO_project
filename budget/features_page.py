"""The page on which a person reads the lists of features and marks lines to delete, and the step that applies the marks.

    ../.venv-brick/bin/python features_page.py page  --tag T      writes data/budget_runs/features_review/index.html
    ../.venv-brick/bin/python features_page.py apply marks.json   deletes the marked lines (and the lines under them)

The page shows, per original: its eight pictures, the description the list was made from, and the list. Lines that the
check on the original already removed are shown struck through. Ticking a line marks it for deletion; the button at the
top saves the marks as a file (marks.json: {original: [line ids]}). Nothing can be added or reworded on the page.
After `apply`, run `features.py freeze`.
"""

import argparse
import html
import json
from pathlib import Path

from PIL import Image

import features as F

OUT = F.RUNS / "features_review"

CSS = """
body { font: 15px/1.5 -apple-system, "PingFang SC", sans-serif; color: #1c1c1c; background: #f6f5f2; margin: 0;
       padding: 0 28px 80px; }
header { position: sticky; top: 0; background: #f6f5f2; padding: 14px 0 10px; border-bottom: 1px solid #d8d5ce; z-index: 2; }
h1 { font-size: 20px; margin: 0 0 4px; }
header p { margin: 2px 0; color: #444; max-width: 1000px; }
button { font: inherit; padding: 5px 14px; border: 1px solid #8a8a8a; border-radius: 4px; background: #fff; cursor: pointer; }
section { margin-top: 34px; padding-top: 8px; border-top: 1px solid #d8d5ce; }
h2 { font-size: 17px; margin: 6px 0; }
h2 span { font-weight: 400; color: #666; font-size: 14px; margin-left: 8px; }
.sheet { width: 100%; max-width: 1280px; display: block; cursor: zoom-in; background: #dfe3e8; }
.desc { max-width: 900px; margin: 10px 0; padding: 8px 12px; background: #fff; border-left: 3px solid #7d8ea3; }
ul { list-style: none; margin: 0; padding: 0; max-width: 900px; }
li { padding: 2px 0; }
li label { cursor: pointer; display: inline-block; padding: 1px 6px; border-radius: 3px; }
li input { margin-right: 8px; }
li.marked label { background: #f7dcd9; text-decoration: line-through; color: #8a3a32; }
li.gone { color: #999; text-decoration: line-through; padding-left: 27px; }
li.gone::after { content: "  （原作自己答否，已删）"; text-decoration: none; font-size: 12px; }
.id { color: #888; font-size: 12px; margin-right: 6px; }
#zoom { position: fixed; inset: 0; background: rgba(0,0,0,.88); display: none; align-items: center;
        justify-content: center; cursor: zoom-out; z-index: 5; }
#zoom img { max-width: 97vw; max-height: 97vh; }
"""

JS = """
const KEY = 'features_review_marks';
let marks = JSON.parse(localStorage.getItem(KEY) || '{}');
function refresh() {
  let n = 0;
  document.querySelectorAll('li[data-id]').forEach(li => {
    const on = (marks[li.dataset.file] || []).includes(li.dataset.id);
    li.classList.toggle('marked', on);
    li.querySelector('input').checked = on;
    n += on;
  });
  document.getElementById('count').textContent = n;
}
document.querySelectorAll('li[data-id] input').forEach(box => box.onchange = () => {
  const li = box.closest('li'), f = li.dataset.file, id = li.dataset.id;
  const under = [...document.querySelectorAll(`li[data-file="${f}"]`)]
      .filter(x => x.dataset.id === id || x.dataset.id.startsWith(id + '.')).map(x => x.dataset.id);
  let cur = new Set(marks[f] || []);
  under.forEach(x => box.checked ? cur.add(x) : cur.delete(x));
  marks[f] = [...cur];
  localStorage.setItem(KEY, JSON.stringify(marks));
  refresh();
});
document.getElementById('save').onclick = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(marks, null, 1)], {type: 'application/json'}));
  a.download = 'marks.json';
  a.click();
};
document.getElementById('clear').onclick = () => {
  if (confirm('清空所有标记？')) { marks = {}; localStorage.setItem(KEY, '{}'); refresh(); }
};
const z = document.getElementById('zoom');
document.querySelectorAll('.sheet').forEach(i => i.onclick = () => { z.firstElementChild.src = i.src; z.style.display = 'flex'; });
z.onclick = () => z.style.display = 'none';
refresh();
"""


def sheet(file: str) -> str:
    """The original's eight pictures as one picture, four in a row."""
    dest = OUT / "img" / f"{file}.jpg"
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        ims = [Image.open(p).convert("RGB").resize((640, 480)) for p in F.pictures(F.ORIGINAL_VIEWS / file / "views")]
        s = Image.new("RGB", (2560, 960), "white")
        for k, im in enumerate(ims):
            s.paste(im, ((k % 4) * 640, (k // 4) * 480))
        s.save(dest, quality=86)
    return f"img/{file}.jpg"


def block(file: str) -> str:
    cur = F.read_list(file) or F.read_list(file, "draft/list.json")
    if not cur:
        return ""
    removed_file = F.FEATURES / file / "filter" / "removed.json"
    removed = json.load(open(removed_file)) if removed_file.exists() else []
    draft = F.read_list(file, "draft/list.json") or cur
    kept_ids = {x["id"] for x in cur["lines"]}
    rows = []
    for x in draft["lines"]:   # the draft's order, so removed lines stay where they were
        pad = 22 * x["id"].count(".")
        text = f'<span class="id">{x["id"]}</span>{html.escape(x["text"])}'
        if x["id"] in kept_ids:
            rows.append(f'<li data-file="{file}" data-id="{x["id"]}" style="margin-left:{pad}px">'
                        f'<label><input type="checkbox">{text}</label></li>')
        else:
            rows.append(f'<li class="gone" style="margin-left:{pad}px">{text}</li>')
    info = json.load(open(F.T.DATA / "originals" / file / "final.json"))
    return (f'<section><h2>{html.escape(info["name"])}<span>{file} · {info["n"]} 个零件 · 清单 {len(cur["lines"])} 条'
            f'{"，另有 %d 条已被筛掉" % len(removed) if removed else ""} · 状态 {cur["status"]}</span></h2>'
            f'<img class="sheet" src="{sheet(file)}" alt="">'
            f'<div class="desc">{html.escape(cur.get("description", ""))}</div><ul>{"".join(rows)}</ul></section>')


def page(a) -> None:
    files = F.files_of(a)
    body = "".join(block(f) for f in files)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(f"""<!doctype html><html lang="zh"><head><meta charset="utf-8">
<title>特征清单：人工过一遍</title><style>{CSS}</style></head><body>
<header><h1>特征清单：人工过一遍</h1>
<p>每个原作：8 个视角的图、模型写的描述、由描述拆出的清单。勾选一条表示删掉它，它下面的条会一起删。只能删，不能改写。</p>
<p>已标记 <b id="count">0</b> 条 <button id="save">保存标记（下载 marks.json）</button> <button id="clear">清空</button></p></header>
{body}
<div id="zoom"><img alt=""></div><script>{JS}</script></body></html>""", encoding="utf-8")
    print("wrote", OUT / "index.html", "for", len(files), "originals")


def apply(a) -> None:
    try:
        marks = json.loads(Path(a.marks).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Marks file not found: {a.marks}. Export marks.json from the review page and pass its saved path.") from None
    for file, ids in sorted(marks.items()):
        cur = F.read_list(file)
        if not cur or not ids:
            continue
        if cur["status"] == "frozen":
            print(f"{file}: already frozen, left as it is")
            continue
        gone = set(ids)
        lines = []
        for x in cur["lines"]:   # upper lines come first, so a line under a deleted one is caught here
            if x["id"] in gone or x["of"] in gone:
                gone.add(x["id"])
            else:
                lines.append(x)
        deleted = [x for x in cur["lines"] if x["id"] in gone]
        d = F.FEATURES / file / "human"
        d.mkdir(parents=True, exist_ok=True)
        json.dump(deleted, open(d / "removed.json", "w"), indent=1, ensure_ascii=False)
        F.write_list(file, cur["status"], lines, **{k: cur[k] for k in ("draft_hash", "description", "words") if k in cur})
        print(f"{file}: {len(deleted)} lines deleted, {len(lines)} left")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="step", required=True)
    p = sub.add_parser("page")
    p.add_argument("--tag")
    p.add_argument("--files", nargs="+", default=[])
    q = sub.add_parser("apply")
    q.add_argument("marks")
    a = ap.parse_args()
    {"page": page, "apply": apply}[a.step](a)


if __name__ == "__main__":
    main()
