"""Tables from the feature answers: score per set of runs and level, and one group of runs against another.

    ../.venv-brick/bin/python features_compare.py --a pilot30_base_1 pilot30_base_2 --b pilot30_ref_1 pilot30_ref_2
    ... --without marks.json      leave out lines a person marked for deletion (before they are applied)
    ... --name r2                 a second round of judging

Scores are computed here from the stored yes / no of every line and the list as it is now, so deleting lines from a
list changes the scores without asking the model again. A line counts when it and every line it hangs under were
answered yes.

Group against group, per level, over the originals that every run of both groups has:
    mean score of each group (an original's score in a group = mean over the group's runs);
    the difference b - a with a 95% interval from resampling originals;
    on how many originals b is higher / a is higher / equal;
    how far two runs of the same group are apart on the same original (mean absolute difference): the size of chance.
"""

import argparse
import json
import random
from pathlib import Path

import features as F


def scores(tag: str, name: str, without: dict) -> dict:
    """{(original, level): score} of one set of runs."""
    folder = "features" + (f"_{name}" if name else "")
    out, lists = {}, {}
    for p in sorted((F.RUNS / tag).glob(f"*/*/{folder}/answers.json")):
        r = json.load(open(p))
        f = r["file"]
        if f not in lists:
            gone, lines = set(without.get(f, [])), []
            for x in F.read_list(f)["lines"]:
                if x["id"] in gone or x["of"] in gone:
                    gone.add(x["id"])
                else:
                    lines.append(x)
            lists[f] = lines
        lines = lists[f]
        if any(x["id"] not in r["answers"] for x in lines):
            continue   # judged with another list
        ok = F.kept(lines, r["answers"])
        out[(f, r["level"])] = sum(ok.values()) / len(lines)
    return out


def interval(diffs: list, rounds: int = 10000, seed: int = 0) -> tuple:
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(rounds))
    return means[int(0.025 * rounds)], means[int(0.975 * rounds)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--a", nargs="+", required=True, help="runs of the first group")
    ap.add_argument("--b", nargs="+", default=[], help="runs of the second group")
    ap.add_argument("--name", default="")
    ap.add_argument("--without", help="marks.json from the review page")
    ap.add_argument("--out", help="also write the numbers to this file")
    a = ap.parse_args()
    without = json.load(open(a.without)) if a.without else {}
    tags = a.a + a.b
    s = {t: scores(t, a.name, without) for t in tags}
    levels = [lv for lv in F.LEVELS if any(k[1] == lv for t in tags for k in s[t])]
    res = {"runs": {}, "groups": {}}

    print("share of the original's lines kept (mean over originals; number of originals)\n")
    print(f"{'runs':20s}" + "".join(f"{lv:>18s}" for lv in levels))
    for t in tags:
        row = []
        for lv in levels:
            v = [x for (f, l), x in s[t].items() if l == lv]
            res["runs"].setdefault(t, {})[lv] = {"n": len(v), "mean": sum(v) / len(v) if v else None}
            row.append(f"{sum(v) / len(v):>12.3f} ({len(v):2d})" if v else f"{'-':>18s}")
        print(f"{t:20s}" + "".join(row))
    if not a.b:
        return

    def spread(group, f, lv):
        v = [s[t][(f, lv)] for t in group]
        return max(v) - min(v) if len(v) > 1 else None

    print("\nb against a, per level")
    for lv in levels:
        common = sorted(set.intersection(*[{f for (f, l) in s[t] if l == lv} for t in tags]))
        if not common:
            continue
        ma = [sum(s[t][(f, lv)] for t in a.a) / len(a.a) for f in common]
        mb = [sum(s[t][(f, lv)] for t in a.b) / len(a.b) for f in common]
        d = [y - x for x, y in zip(ma, mb)]
        lo, hi = interval(d)
        up, down = sum(v > 1e-9 for v in d), sum(v < -1e-9 for v in d)
        chance = [v for g in (a.a, a.b) for f in common for v in [spread(g, f, lv)] if v is not None]
        row = {"n": len(common), "a": sum(ma) / len(ma), "b": sum(mb) / len(mb), "diff": sum(d) / len(d), "low": lo,
               "high": hi, "b_higher": up, "a_higher": down, "equal": len(d) - up - down,
               "same_group_apart": sum(chance) / len(chance) if chance else None}
        res["groups"][lv] = row
        print(f"  {lv:15s} n={row['n']:2d}  a {row['a']:.3f}  b {row['b']:.3f}  b-a {row['diff']:+.3f} "
              f"[{lo:+.3f}, {hi:+.3f}]  b higher on {up}, a higher on {down}, equal {row['equal']}"
              + (f"  | two runs of one group differ by {row['same_group_apart']:.3f}" if chance else ""))
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
