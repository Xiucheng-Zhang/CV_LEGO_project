"""The rows of the overview figure (figures/overview.tex): some checklist lines of one original, whether each is kept
in GPT's design at the four budgets, and the numbers of each line. Read from the stored runs; calls no model.

    ../../.venv-brick/bin/python overview_rows.py     writes ../figures/overview_rows.tex
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "budget"))
import order as O             # noqa: E402

FILE, TAG = "6743-1", "pilot30_base_1"          # Street Speeder, GPT run 1
SHOW = ["1.1", "4.1", "5.3", "5.4", "6", "7", "8", "9.1"]
MARK = "6"                                     # the line of the picture (the wing)
RUN = ROOT / "data" / "budget_runs" / TAG / FILE


def nth(k):
    return f"{k}{'th' if 10 < k % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"


def pct(v):
    return "--" if v is None else f"{round(100 * v)}\\%"


rows = O.load(TAG, FILE, False)
ans = [json.load(open(RUN / lv / "features" / "answers.json")) for lv in O.LEVELS]
res = [json.load(open(RUN / lv / "result.json"))["judge"] for lv in O.LEVELS]
assert all(r["ok"] for r in res)
# kept at a budget, as the score counts it: the line and every line it hangs under are answered yes
kept = [[not lost for lost in r["lost"]] for r in rows]
for k, a in enumerate(ans):                    # the stored totals must agree with the rows
    assert sum(row[k] for row in kept) == a["kept"], (k, a["kept"])
factors = json.load(open(ROOT / "data" / "features" / FILE / "parts" / "factors.json"))["lines"]

out = ["% written by scripts/overview_rows.py", f"\\def\\ovlines{{{len(rows)}}}", f"\\def\\ovshown{{{len(SHOW)}}}",
       f"\\def\\ovmarkparts{{{factors[MARK]['parts']}}}"]
for name, a, r in zip(("a", "b", "c", "d"), ans, res):
    out.append(f"\\def\\ovkept{name}{{{a['kept']}}}\\def\\ovparts{name}{{{r['pieces']}}}")
for i, ident in enumerate(SHOW):
    k, r = next((k, r) for k, r in enumerate(rows) if r["id"] == ident)
    dots = "{" + "".join("1" if x else "0" for x in kept[k]) + "}"
    con = "--" if r["contrast"] is None else f"{r['contrast']:.2f}"
    out.append(f"\\ovrow{{{i}}}{{{int(ident == MARK)}}}{{{r['text']}}}{dots}{{{r['stays']}}}"
               f"{{{pct(r['area'])}}}{{{nth(k + 1)}}}{{{pct(r['away'])}}}{{{con}}}")
(HERE.parent / "figures" / "overview_rows.tex").write_text("\n".join(out) + "\n")
print("\n".join(out))
