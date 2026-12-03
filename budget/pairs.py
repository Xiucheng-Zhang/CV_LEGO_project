"""Which of two redesigns looks more like the original: the pairwise comparison.

One request shows three pictures: the original and two redesigns of it, each as its eight views tiled into one picture.
The model answers A or B. Every pair is asked in both orders. From the wins, each (set of runs, level) gets one score
on a common scale (Bradley-Terry, reported like Elo: 400 points = ten to one).

Pairs, per original:
    same level, two different sets of runs            (which approach is better at this level)
    neighbouring levels, the same set of runs         (only with --across: joins the levels into one scale)

Run from budget/ with ../.venv-brick/bin/python. Nothing is sent without --send; --fake answers by chance.

    pairs.py plan --tags T1 T2 ...  [--across]            how many requests there would be
    pairs.py ask  --tags T1 T2 ...  [--across] [--send]   ask what is not answered yet
    pairs.py fit  --tags T1 T2 ...  [--across]            the scores, and wins between sets of runs level by level

Answers are kept in data/budget_runs/pairs[_fake]/<original>/<pair>/ (what was sent, the reply, answer.json).
Pictures come from `features.py views`.
"""

import argparse
import itertools
import json
import math
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

import ask as A
import features as F

LEVELS = [lv for lv in F.LEVELS if lv != "full"]

PROMPT = """The first picture shows a LEGO model, the original, from eight sides. The second picture shows redesign A of it and the third picture shows redesign B, each from the same eight sides.

Which redesign looks more like the original? Judge only what you can see.

Answer with exactly one character, A or B.
"""


def sheet(folder: Path) -> Path:
    """The eight views of a model tiled into one picture, four in a row."""
    dest = folder / "sheet.jpg"
    pictures = F.need_views(folder, str(folder))
    if not dest.exists() or any(p.stat().st_mtime_ns > dest.stat().st_mtime_ns for p in pictures):
        s = Image.new("RGB", (2560, 960), "white")
        for k, p in enumerate(pictures):
            with Image.open(p) as im:
                s.paste(im.convert("RGB").resize((640, 480)), ((k % 4) * 640, (k // 4) * 480))
        s.save(dest, quality=88)
    return dest


def plan(a) -> list:
    """Every request: (original, (tag, level) shown as A, (tag, level) shown as B)."""
    files = a.files or sorted(set.intersection(*[set(F.files_of(argparse.Namespace(files=[], tag=t))) for t in a.tags]))
    out = []
    for f in files:
        have = {(t, lv) for t in a.tags for g, lv in F.designs(t, [f], a.levels) if g == f}
        pairs = [((t1, lv), (t2, lv)) for lv in a.levels for t1, t2 in itertools.combinations(a.tags, 2)]
        if a.across:
            pairs += [((t, l1), (t, l2)) for t in a.tags for l1, l2 in zip(a.levels, a.levels[1:])]
        for x, y in pairs:
            if x in have and y in have:
                out += [(f, x, y), (f, y, x)]
    return out


def folder(a, f: str, x: tuple, y: tuple) -> Path:
    return F.RUNS / ("pairs_fake" if a.fake else "pairs") / f / f"{x[0]}.{x[1]}__{y[0]}.{y[1]}"


def cmd_plan(a) -> None:
    jobs = plan(a)
    todo = [j for j in jobs if not (folder(a, *j) / "answer.json").exists()]
    print(f"{len(jobs)} requests over {len({j[0] for j in jobs})} originals; {len(todo)} not answered yet")


def cmd_ask(a) -> None:
    jobs = [j for j in plan(a) if a.redo or not (folder(a, *j) / "answer.json").exists()]
    folders = {F.ORIGINAL_VIEWS / f / "views" for f, _, _ in jobs}
    folders.update(F.design_dir(t, f, lv) / "views" for f, x, y in jobs for t, lv in (x, y))
    sheets = {path: sheet(path) for path in sorted(folders)}

    def one(job) -> bool:
        f, x, y = job
        keep = folder(a, f, x, y)
        images = [sheets[F.ORIGINAL_VIEWS / f / "views"], sheets[F.design_dir(x[0], f, x[1]) / "views"],
                  sheets[F.design_dir(y[0], f, y[1]) / "views"]]
        if a.send:
            res = A.ask(PROMPT, images, keep, model=a.model, effort=a.effort)
            reply = res["reply"] if res["status"] == "ok" else None
        elif a.fake:
            reply = A.fake(PROMPT, images, keep, "A" if A.coin(str(keep), 0.5) == "yes" else "B")["reply"]
        else:
            A.write_request(keep, PROMPT, images)
            return False
        pick = (reply or "").strip().strip("*.`\"' ").upper()
        if pick not in ("A", "B"):
            return True
        json.dump({"file": f, "A": list(x), "B": list(y), "winner": list(x if pick == "A" else y)},
                  open(keep / "answer.json", "w"))
        return False

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        unusable = sum(ex.map(one, jobs))
    how = "sent" if a.send else "answered by chance (--fake)" if a.fake else "written down, not sent"
    print(f"{len(jobs)} requests {how}" + (f"; {unusable} replies could not be read" if unusable else ""))
    if jobs and not a.send:
        print("--- one request:", folder(a, *jobs[0]))


def bradley_terry(wins: dict, items: list, rounds: int = 2000) -> dict:
    """Strengths p with P(i beats j) = p_i / (p_i + p_j), by the usual iteration; returned as Elo-like points with
    mean 1000. Half a win is added to every pair that met, so that an item that never lost keeps a finite score."""
    w = {i: {j: wins.get((i, j), 0) + (0.5 if (wins.get((i, j), 0) + wins.get((j, i), 0)) else 0) for j in items if j != i}
         for i in items}
    p = {i: 1.0 for i in items}
    for _ in range(rounds):
        new = {}
        for i in items:
            won = sum(w[i].values())
            den = sum((w[i][j] + w[j][i]) / (p[i] + p[j]) for j in items if j != i and (w[i][j] + w[j][i]))
            new[i] = won / den if den else p[i]
        norm = math.exp(sum(math.log(v) for v in new.values()) / len(new))
        new = {i: v / norm for i, v in new.items()}
        if max(abs(new[i] - p[i]) for i in items) < 1e-10:
            p = new
            break
        p = new
    return {i: 1000 + 400 * math.log10(p[i]) for i in items}


def cmd_fit(a) -> None:
    wins, per_file = {}, {}
    for f, x, y in plan(a):
        p = folder(a, f, x, y) / "answer.json"
        if not p.exists():
            continue
        r = json.load(open(p))
        win = tuple(r["winner"])
        lose = y if win == x else x
        wins[(win, lose)] = wins.get((win, lose), 0) + 1
        per_file.setdefault((f, frozenset((x, y))), []).append(win)
    if not wins:
        sys.exit("no answers yet")
    items = sorted({i for pair in wins for i in pair}, key=lambda i: (a.levels.index(i[1]), i[0]))
    score = bradley_terry(wins, items)
    joined = "one scale over all levels" if a.across else "levels are NOT joined: compare scores only within a level"
    print(f"score per set of runs and level ({joined})\n")
    print(f"{'runs':22s}" + "".join(f"{lv:>16s}" for lv in a.levels))
    for t in a.tags:
        print(f"{t:22s}" + "".join(f"{score[(t, lv)]:>16.0f}" if (t, lv) in score else f"{'-':>16s}" for lv in a.levels))
    print("\nsame level, one set of runs against another: originals on which the first wins both orders / the second "
          "wins both / the two orders disagree")
    for lv in a.levels:
        for t1, t2 in itertools.combinations(a.tags, 2):
            first = second = split = 0
            for (f, pair), won in per_file.items():
                if pair != frozenset(((t1, lv), (t2, lv))) or len(won) < 2:
                    continue
                n1 = sum(w == (t1, lv) for w in won)
                first, second, split = first + (n1 == 2), second + (n1 == 0), split + (n1 == 1)
            if first + second + split:
                print(f"  {lv:15s} {t1} vs {t2}: {first} / {second} / {split}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("step", choices=("plan", "ask", "fit"))
    ap.add_argument("--tags", nargs="+", required=True)
    ap.add_argument("--files", nargs="+", default=[])
    ap.add_argument("--levels", default=",".join(LEVELS))
    ap.add_argument("--across", action="store_true", help="also compare neighbouring levels of the same set of runs")
    ap.add_argument("--send", action="store_true", help="call the model; without it nothing is sent")
    ap.add_argument("--fake", action="store_true", help="answers by chance, no model: to test the scripts")
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--model", default="gpt-6-astra")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    a.levels = [lv for lv in a.levels.split(",") if lv]
    if a.send and a.fake:
        sys.exit("--send and --fake cannot be used together")
    globals()["cmd_" + a.step](a)


if __name__ == "__main__":
    main()
