"""A person's blind choice between two redesigns, and how it agrees with the two automatic numbers.

    ../.venv-brick/bin/python blind.py page  --name v1 --tags T1 T2 --levels quarter,eighth
    ../.venv-brick/bin/python blind.py score --name v1 results.json

`page` writes data/budget_runs/blind_<name>/index.html: one pair at a time, the original above and two redesigns of
the same level below, left and right in a random order fixed by the name. The pictures carry no hint of which set of
runs a design comes from; which is which is kept in data/blind_keys/<name>.json, outside the folder that is served.
The person clicks the one that looks more like the original (or "about the same") and saves the answers as a file.

`score` reads that file and reports, over the pairs the person decided:
    how often the pairwise judge (pairs.py) picked the same design;
    how often the design the person picked has the higher feature score (features.py).
"""

import argparse
import json
import random
import shutil
import sys
from pathlib import Path

import features as F
import pairs as P

KEYS = F.T.DATA / "blind_keys"

PAGE = """<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>哪个更像原作</title><style>
body { font: 15px/1.5 -apple-system, "PingFang SC", sans-serif; background: #f6f5f2; color: #1c1c1c; margin: 0; padding: 14px 22px 40px; }
h1 { font-size: 18px; margin: 0 0 4px; } p { margin: 2px 0 8px; color: #444; }
img { width: 100%; display: block; background: #dfe3e8; }
.orig { max-width: 1100px; margin: 0 auto 12px; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.cap { font-weight: 600; margin: 4px 0; }
.bar { display: flex; gap: 10px; justify-content: center; margin: 14px 0; }
button { font: inherit; padding: 8px 22px; border: 1px solid #8a8a8a; border-radius: 5px; background: #fff; cursor: pointer; }
button.on { background: #1f6f3f; color: #fff; border-color: #1f6f3f; }
.nav { display: flex; gap: 10px; align-items: center; justify-content: center; }
</style></head><body>
<h1>哪个更像原作</h1>
<p>上面是原作，下面是两个零件更少的重新设计。选看起来更像原作的那个。键盘：← 左边，→ 右边，↓ 差不多，空格 下一题。</p>
<div class="orig"><div class="cap">原作</div><img id="o"></div>
<div class="two"><div><div class="cap">左</div><img id="l"></div><div><div class="cap">右</div><img id="r"></div></div>
<div class="bar"><button data-v="left">左边更像</button><button data-v="same">差不多</button><button data-v="right">右边更像</button></div>
<div class="nav"><button id="prev">上一题</button><span id="where"></span><button id="next">下一题</button>
<button id="save">保存答案（下载 results.json）</button></div>
<script>
const N = __N__, KEY = 'blind___NAME__';
let ans = JSON.parse(localStorage.getItem(KEY) || '{}'), k = 0;
while (k < N - 1 && ans[k] !== undefined) k++;
function show() {
  const id = String(k).padStart(3, '0');
  o.src = `img/${id}_o.jpg`; l.src = `img/${id}_l.jpg`; r.src = `img/${id}_r.jpg`;
  where.textContent = `第 ${k + 1} / ${N} 题，已答 ${Object.keys(ans).length}`;
  document.querySelectorAll('.bar button').forEach(b => b.classList.toggle('on', ans[k] === b.dataset.v));
}
function pick(v) { ans[k] = v; localStorage.setItem(KEY, JSON.stringify(ans)); show(); }
document.querySelectorAll('.bar button').forEach(b => b.onclick = () => pick(b.dataset.v));
prev.onclick = () => { if (k > 0) { k--; show(); } };
next.onclick = () => { if (k < N - 1) { k++; show(); } };
document.onkeydown = e => {
  if (e.key === 'ArrowLeft') pick('left'); else if (e.key === 'ArrowRight') pick('right');
  else if (e.key === 'ArrowDown') pick('same'); else if (e.key === ' ') { e.preventDefault(); next.onclick(); }
};
save.onclick = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify({name: '__NAME__', answers: ans}, null, 1)], {type: 'application/json'}));
  a.download = 'results.json'; a.click();
};
show();
</script></body></html>
"""


def page(a) -> None:
    t1, t2 = a.tags
    files = sorted(set(F.files_of(argparse.Namespace(files=[], tag=t1))) & set(F.files_of(argparse.Namespace(files=[], tag=t2))))
    rng = random.Random(a.name)
    items = []
    for f in files:
        for lv in a.levels:
            if (f, lv) in F.designs(t1, [f], [lv]) and (f, lv) in F.designs(t2, [f], [lv]):
                left, right = rng.sample([t1, t2], 2)
                items.append({"file": f, "level": lv, "left": left, "right": right})
    rng.shuffle(items)
    out = F.RUNS / f"blind_{a.name}"
    shutil.rmtree(out, ignore_errors=True)
    (out / "img").mkdir(parents=True)
    for k, it in enumerate(items):
        shutil.copy(P.sheet(F.ORIGINAL_VIEWS / it["file"] / "views"), out / "img" / f"{k:03d}_o.jpg")
        shutil.copy(P.sheet(F.design_dir(it["left"], it["file"], it["level"]) / "views"), out / "img" / f"{k:03d}_l.jpg")
        shutil.copy(P.sheet(F.design_dir(it["right"], it["file"], it["level"]) / "views"), out / "img" / f"{k:03d}_r.jpg")
    (out / "index.html").write_text(PAGE.replace("__N__", str(len(items))).replace("__NAME__", a.name), encoding="utf-8")
    KEYS.mkdir(parents=True, exist_ok=True)
    json.dump({"name": a.name, "tags": a.tags, "items": items}, open(KEYS / f"{a.name}.json", "w"), indent=1)
    print(f"wrote {out / 'index.html'}: {len(items)} pairs; key in {KEYS / (a.name + '.json')}")


def feature_score(tag: str, f: str, lv: str):
    p = F.design_dir(tag, f, lv) / "features" / "answers.json"
    return json.load(open(p))["score"] if p.exists() else None


def judge_pick(f: str, x: tuple, y: tuple):
    """The pairwise judge's choice between two designs: the one it picked in both orders, else None."""
    won = []
    for a_, b_ in ((x, y), (y, x)):
        p = F.RUNS / "pairs" / f / f"{a_[0]}.{a_[1]}__{b_[0]}.{b_[1]}" / "answer.json"
        if not p.exists():
            return None
        won.append(tuple(json.load(open(p))["winner"]))
    return won[0] if won[0] == won[1] else "split"


def score(a) -> None:
    res = json.load(open(a.results))
    key = json.load(open(KEYS / f"{res['name']}.json"))
    if res["name"] != a.name:
        sys.exit(f"these answers belong to the page '{res['name']}'")
    decided = same = 0
    by_tag = {t: 0 for t in key["tags"]}
    judge = {"same": 0, "other": 0, "split": 0, "none": 0}
    feat = {"higher": 0, "lower": 0, "equal": 0, "none": 0}
    for k, v in res["answers"].items():
        it = key["items"][int(k)]
        if v == "same":
            same += 1
            continue
        decided += 1
        win, lose = (it["left"], it["right"]) if v == "left" else (it["right"], it["left"])
        by_tag[win] += 1
        j = judge_pick(it["file"], (win, it["level"]), (lose, it["level"]))
        judge["none" if j is None else "split" if j == "split" else "same" if j == (win, it["level"]) else "other"] += 1
        sw, sl = feature_score(win, it["file"], it["level"]), feature_score(lose, it["file"], it["level"])
        feat["none" if sw is None or sl is None else "higher" if sw > sl else "lower" if sw < sl else "equal"] += 1
    print(f"{len(res['answers'])} answered: {decided} decided, {same} 'about the same'")
    print("the person preferred:", ", ".join(f"{t} {n}" for t, n in by_tag.items()))
    print(f"pairwise judge on the decided pairs: same choice {judge['same']}, the other one {judge['other']}, "
          f"its two orders disagree {judge['split']}, not judged {judge['none']}")
    print(f"feature score of the design the person picked: higher {feat['higher']}, lower {feat['lower']}, "
          f"equal {feat['equal']}, not scored {feat['none']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step", choices=("page", "score"))
    ap.add_argument("results", nargs="?")
    ap.add_argument("--name", required=True)
    ap.add_argument("--tags", nargs=2)
    ap.add_argument("--levels", default="quarter,eighth")
    a = ap.parse_args()
    a.levels = a.levels.split(",")
    {"page": page, "score": score}[a.step](a)


if __name__ == "__main__":
    main()
