"""Pairwise wins (plan vs plain), the 30 originals, and the sizes of designs. No model call."""
import csv, json, statistics as st, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
BUDGET = HERE.parent.parent / "budget"
sys.path.insert(0, str(BUDGET))
DATA = BUDGET.parent / "data"
LEVELS = ["three_quarters", "half", "quarter", "eighth"]
FILES = [ln.strip() for ln in open(DATA / "pilot30.txt") if ln.strip()]
P = DATA / "budget_runs" / "pairs"
out = {}
def wins(a, b):
    res = {}
    for lv in LEVELS:
        c = {"a": 0, "b": 0, "split": 0, "n": 0}
        for f in FILES:
            x = P / f / f"{a}.{lv}__{b}.{lv}" / "answer.json"
            y = P / f / f"{b}.{lv}__{a}.{lv}" / "answer.json"
            if not (x.exists() and y.exists()):
                continue
            ax, ay = json.load(open(x)), json.load(open(y))
            def who(ans, first, second):
                return ans["winner"][0]
            w1, w2 = who(ax, a, b), who(ay, b, a)
            c["n"] += 1
            if w1 == w2 == a: c["a"] += 1
            elif w1 == w2 == b: c["b"] += 1
            else: c["split"] += 1
        res[lv] = c
    return res
for a, b in (("pilot30_base_1", "pilot30_plan_1"), ("pilot30_base_2", "pilot30_plan_1"), ("pilot30_base_1", "pilot30_base_2")):
    r = wins(a, b); out[f"{a}__{b}"] = r
    print(a, "vs", b, r)

rows = {r["file"]: r for r in csv.DictReader(open(DATA / "originals_final.csv"))}
kinds, parts = {}, []
for f in FILES:
    r = rows[f]; kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    j = json.load(open(DATA / "originals" / f / "final.json"))
    n = j.get("pieces") or j.get("n") or sum(sum(c.values()) for c in j["set"].values())
    parts.append(n)
print(kinds, "parts", min(parts), st.median(parts), max(parts))
print("keys of final.json:", list(json.load(open(DATA / "originals" / FILES[0] / "final.json")).keys()))
out["kinds"] = kinds; out["parts"] = {"min": min(parts), "median": st.median(parts), "max": max(parts)}
names = {f: (rows[f]["name"], rows[f]["kind"], parts[i]) for i, f in enumerate(FILES)}
out["names"] = names
for f in ("21011-1", "6743-1", "107-2", "40143-1", "40380-1", "6695-1", "40180-1", "40144-1", "21013-1"):
    print(f, names[f])
json.dump(out, open(HERE.parent / "figures" / "stats2.json", "w"), indent=1)
