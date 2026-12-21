"""Which of an original's features go as the part budget shrinks, and what that goes together with.

Reads only what features.py and ground.py have already written; calls no model.

    python3 order.py [TAG ...] [--files FILE ...] [--show FILE] [--flat]

For one set of runs (a tag; default pilot30_base_1) and every original, the lines of the feature list that are lost at
each budget, from 3/4 down to 1/8. A line is lost at a budget when it does not count there (answered no, or it hangs
under a line answered no; --flat: answered no). Lost lines add up: a line lost at 1/2 stays on the list of lost lines
at 1/4 and 1/8.

Numbers a line has, each computed without a model's opinion of the line:
    place     where the line stands in the list, which follows the description: 0 = first line, 1 = last
    area      } of the pieces that show the thing the line is about (ground.py):
    away      } share of the pictures they fill, how far from the model's centre they sit,
    contrast  } how much their colour differs from what is next to them
The last three exist only for originals that ground.py has been run on, and only for lines tied to pieces.

Printed:
    --show FILE   the lines of that original newly lost at each budget, with their numbers
    lost / kept   per budget and number: its mean over the lines lost by then and over the lines still kept
    together      Spearman's rank correlation between every two of: stays (at how many budgets, counted from 3/4, the
                  line is still kept before it is first lost: 0..4) and the four numbers. Once over all lines
                  together, and once inside each original with the mean taken over the originals: the second leaves
                  out what only differs from one original to the next.
"""
import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
LEVELS = ["three_quarters", "half", "quarter", "eighth"]
NAMES = ["3/4", "1/2", "1/4", "1/8"]
NUMBERS = ["place", "area", "away", "contrast"]


def load(tag: str, file: str, flat: bool) -> list | None:
    """The lines of an original with what is known of each, or None when a budget has no answers."""
    lines = json.load(open(DATA / "features" / file / "list.json"))["lines"]
    paths = [DATA / "budget_runs" / tag / file / lv / "features" / "answers.json" for lv in LEVELS]
    if not all(p.exists() for p in paths):
        return None
    answers = [json.load(open(p))["answers"] for p in paths]
    f = DATA / "features" / file / "parts" / "factors.json"
    factors = json.load(open(f))["lines"] if f.exists() else {}
    out = []
    for k, x in enumerate(lines):
        row = {"file": file, "id": x["id"], "text": x["text"], "place": k / (len(lines) - 1)}
        lost, gone = [], False
        for a in answers:
            ok, up = bool(a[x["id"]]), x["of"]
            while ok and up is not None and not flat:      # a line counts only if every line it hangs under does
                ok, up = bool(a[up]), next(y["of"] for y in lines if y["id"] == up)
            gone = gone or not ok
            lost.append(gone)
        row["lost"] = lost
        row["stays"] = lost.index(True) if True in lost else len(lost)
        for name in NUMBERS[1:]:
            row[name] = (factors.get(x["id"]) or {}).get(name)
        out.append(row)
    return out


def ranks(v: list) -> list:
    order = sorted(range(len(v)), key=lambda i: v[i])
    r, i = [0.0] * len(v), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(x: list, y: list) -> float | None:
    if len(x) < 3:
        return None
    a, b = ranks(x), ranks(y)
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    den = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** 0.5
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / den if den else None


def mean(v: list) -> str:
    return f"{sum(v) / len(v):.2f} ({len(v):3d})" if v else f"{'-':>10s}"


def show(rows: list) -> None:
    print(f"\n{rows[0]['file']}: {len(rows)} lines")
    for k, name in enumerate(NAMES):
        new = [r for r in rows if r["stays"] == k]
        print(f"  newly lost at {name}: {len(new)}   (lost by now: {sum(r['lost'][k] for r in rows)})")
        for r in new:
            nums = "  ".join(f"{n} {r[n]:.2f}" if r[n] is not None else f"{n}  -  " for n in NUMBERS)
            print(f"      {r['id']:7s} {r['text'][:52]:52s} {nums}")
    print(f"  never lost: {sum(r['stays'] == len(NAMES) for r in rows)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tags", nargs="*", default=["pilot30_base_1"])
    ap.add_argument("--list", default=str(DATA / "pilot30.txt"), help="file with one original per line")
    ap.add_argument("--files", nargs="+", help="only these originals")
    ap.add_argument("--show", nargs="+", default=[], help="originals whose lost lines are listed")
    ap.add_argument("--flat", action="store_true", help="a line is lost when it is answered no, whatever it hangs under")
    a = ap.parse_args()
    files = a.files or [ln.strip() for ln in open(a.list) if ln.strip()]

    for tag in a.tags:
        per = {f: rows for f in files if (rows := load(tag, f, a.flat))}
        rows = [r for f in per for r in per[f]]
        print(f"\n=== {tag}: {len(per)} originals, {len(rows)} lines, "
              f"{sum(r['area'] is not None for r in rows)} tied to pieces in {sum(any(r['area'] is not None for r in per[f]) for f in per)} originals")
        for f in a.show:
            if f in per:
                show(per[f])

        print("\nmean of each number over the lines lost by a budget, and over the lines still kept (number of lines)")
        print(f"{'':10s}" + "".join(f"{n + ' lost':>14s}{n + ' kept':>14s}" for n in NAMES))
        for name in NUMBERS:
            have = [r for r in rows if r[name] is not None]
            print(f"{name:10s}" + "".join(f"{mean([r[name] for r in have if r['lost'][k]]):>14s}"
                                          f"{mean([r[name] for r in have if not r['lost'][k]]):>14s}" for k in range(len(NAMES))))

        print("\nSpearman between two numbers over the lines that have both (number of lines)")
        cols = ["stays"] + NUMBERS
        print(f"{'':10s}" + "".join(f"{c:>14s}" for c in cols[1:]))
        for i, p in enumerate(cols[:-1]):
            cells = []
            for q in cols[1:]:
                if cols.index(q) <= i:
                    cells.append(f"{'':>14s}")
                    continue
                both = [r for r in rows if r[p] is not None and r[q] is not None]
                s = spearman([r[p] for r in both], [r[q] for r in both])
                cells.append(f"{s:+.2f} ({len(both):3d})".rjust(14) if s is not None else f"{'-':>14s}")
            print(f"{p:10s}" + "".join(cells))

        print("\nthe same inside each original, then the mean over the originals (number of originals where both vary)")
        print(f"{'':10s}" + "".join(f"{c:>14s}" for c in cols[1:]))
        for i, p in enumerate(cols[:-1]):
            cells = []
            for q in cols[1:]:
                if cols.index(q) <= i:
                    cells.append(f"{'':>14s}")
                    continue
                vals = []
                for f in per:
                    both = [r for r in per[f] if r[p] is not None and r[q] is not None]
                    s = spearman([r[p] for r in both], [r[q] for r in both])
                    if s is not None:
                        vals.append(s)
                cells.append(f"{sum(vals) / len(vals):+.2f} ({len(vals):3d})".rjust(14) if vals else f"{'-':>14s}")
            print(f"{p:10s}" + "".join(cells))


if __name__ == "__main__":
    main()
