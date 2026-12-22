"""Appendix table: the 30 originals with their scores at 1/8. Reads figures/scores.json and stats2.json."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
F = HERE.parent / "figures"
sc = json.load(open(F / "scores.json")); names = json.load(open(F / "stats2.json"))["names"]
D = HERE.parent.parent / "data"
aside = {(r["file"]) for r in json.load(open(F / "excluded.json")).get("pilot30_deepseek_t20", []) if r["level"] == "eighth"}
rows = []
for f, (name, kind, n) in names.items():
    lines = len(json.load(open(D / "features" / f / "list.json"))["lines"])
    g = (sc["gpt1|eighth"][f] + sc["gpt2|eighth"][f]) / 2
    c = sc["claude|eighth"].get(f); d = sc["deepseek|eighth"].get(f)
    if f in aside:
        d = "aside"
    rows.append((kind, name, f.split("_")[0], n, lines, g, c, d))
rows.sort(key=lambda r: (r[0], -r[5]))
fmt = lambda v: "--" if v is None else ("$\\dagger$" if v == "aside" else f"{v:.2f}")
with open(F / "originals_table.tex", "w") as fh:
    for kind, name, setno, n, lines, g, c, d in rows:
        name = name.replace("&", r"\&")
        fh.write(f"{kind} & {name} & {setno} & {n} & {lines} & {fmt(g)} & {fmt(c)} & {fmt(d)} \\\\\n")
    fh.write("\\bottomrule\n")   # here, not in the document that includes the table: a rule right after an \\input inside a tabular does not compile
print(open(F / "originals_table.tex").read())
