"""Inventory the downloaded OMR models: submodels, STEP coverage, part counts, Technic share.

Reads  data/sets.json (from fetch_omr.py) and the MPD files it points to.
Writes data/inventory.csv   one row per model file
       data/summary.md      aggregate statistics
Optional: data/ldraw/ldraw/parts.lst (from the LDraw complete.zip) gives part descriptions, used to
classify Technic parts; without it the technic columns are empty.
Run:  python3 -I parse_omr.py
"""
import csv
import json
import os
import re
import statistics
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
PARTS_LST = os.path.join(DATA, "ldraw", "ldraw", "parts.lst")
PRIM_DIR = os.path.join(DATA, "ldraw", "ldraw", "p")


def load_primitives():
    """Stems of LDraw primitives (p/ and p/48/ etc.): geometry helpers, never counted as parts."""
    prim = set()
    if os.path.isdir(PRIM_DIR):
        for dirpath, _, files in os.walk(PRIM_DIR):
            prim.update(f.lower() for f in files if f.lower().endswith(".dat"))
    return prim


PRIMS = load_primitives()


def load_part_descriptions():
    desc = {}
    if os.path.exists(PARTS_LST):
        for line in open(PARTS_LST, encoding="utf-8", errors="replace"):
            m = re.match(r"(\S+)\s+(.*)", line.rstrip())
            if m:
                desc[m.group(1).lower()] = m.group(2).strip()
    return desc


def parse_mpd(path):
    """Return {submodel_name_lower: {'name', 'steps', 'refs': [(filename_lower, is_part)], 'lines'}} in file order."""
    subs, cur = {}, None
    order = []
    for raw in open(path, encoding="utf-8", errors="replace"):
        line = raw.strip()
        if not line:
            continue
        tok = line.split()
        if tok[0] == "0":
            if len(tok) >= 2 and tok[1].upper() == "FILE":
                name = " ".join(tok[2:]).strip().lower()
                cur = subs.setdefault(name, {"name": name, "steps": 0, "refs": [], "geom": 0, "org": ""})
                if name not in order:
                    order.append(name)
            elif len(tok) >= 2 and tok[1].upper() == "NOFILE":
                cur = None
            elif len(tok) >= 2 and tok[1].upper() in ("STEP", "ROTSTEP") and cur is not None:
                cur["steps"] += 1
            elif len(tok) >= 3 and tok[1].upper() == "!LDRAW_ORG" and cur is not None and not cur["org"]:
                cur["org"] = tok[2]
        elif tok[0] in ("2", "3", "4", "5") and cur is not None:
            cur["geom"] += 1  # raw geometry: this FILE block is an inline part, not a submodel
        elif tok[0] == "1" and len(tok) >= 15:
            if cur is None:  # plain .ldr without FILE header
                cur = subs.setdefault("__main__", {"name": "__main__", "steps": 0, "refs": [], "geom": 0, "org": ""})
                order.append("__main__")
            ref = " ".join(tok[14:]).strip().lower().replace("\\", "/")
            cur["refs"].append(ref)
    return [subs[n] for n in order]


def analyse(path, desc):
    subs = parse_mpd(path)
    by_name = {s["name"]: s for s in subs}
    # a reference is a submodel if it matches a FILE name (with or without directory), else a part
    def resolve(ref):
        if ref in by_name:
            return by_name[ref]
        base = ref.rsplit("/", 1)[-1]
        return by_name.get(base)

    flat = Counter()      # part stem -> count, expanded through submodels with multiplicity
    depth_of = {}
    part_like = re.compile(r"part|primitive|shortcut", re.I)

    def is_inline_part(sub):
        """An embedded (unofficial) part definition: counts as one part and is never expanded."""
        if sub["name"].endswith(".dat") or sub["geom"] > 0 or part_like.search(sub["org"] or ""):
            return True
        if sub["refs"]:  # every reference is a primitive, an inline part or unknown -> generated part (LDCad flex parts, motors)
            def partish(r):
                stem = r.rsplit("/", 1)[-1]
                child = resolve(r)
                if child is not None:
                    return not is_inline_part(child)
                return stem in desc
            return not any(partish(r) for r in sub["refs"])
        return False

    def expand(sub, mult, depth, stack):
        depth_of[sub["name"]] = max(depth_of.get(sub["name"], 0), depth)
        for ref in sub["refs"]:
            child = resolve(ref)
            if child is not None and not is_inline_part(child):
                if child["name"] in stack:
                    continue  # malformed recursion
                expand(child, mult, depth + 1, stack | {child["name"]})
            elif child is not None:
                flat["inline:" + child["name"]] += mult
            elif ref.rsplit("/", 1)[-1] in PRIMS:
                continue  # a bare primitive reference inside a model: geometry, not a part
            else:
                flat[ref.rsplit("/", 1)[-1]] += mult

    main = subs[0]
    expand(main, 1, 0, {main["name"]})
    used = [s for s in subs if s["name"] in depth_of]  # real submodels reachable from main (inline parts excluded)
    n_parts = sum(flat.values())
    steps_total = sum(s["steps"] for s in used)
    multi = [s for s in used if len(s["refs"]) >= 4]   # submodels big enough to need steps
    with_step = [s for s in multi if s["steps"] > 0]
    technic = sum(c for stem, c in flat.items() if desc.get(stem, "").lower().startswith("technic")) if desc else ""
    inline = sum(c for stem, c in flat.items() if stem.startswith("inline:"))
    unknown = sum(c for stem, c in flat.items() if stem not in desc and not stem.startswith("inline:")) if desc else ""
    return {
        "n_submodels": len(used),
        "max_depth": max(depth_of.values()) if depth_of else 0,
        "steps_total": steps_total,
        "steps_main": main["steps"],
        "submodels_multi": len(multi),
        "submodels_multi_with_step": len(with_step),
        "step_coverage": round(len(with_step) / len(multi), 3) if multi else "",
        "n_parts": n_parts,
        "n_part_types": len(flat),
        "parts_per_step": round(n_parts / steps_total, 2) if steps_total else "",
        "fine_steps": int(steps_total >= 3 and n_parts / steps_total <= 8),
        "technic_parts": technic,
        "technic_share": round(technic / n_parts, 3) if (desc and n_parts) else "",
        "unknown_parts": unknown,
        "inline_parts": inline,
    }


def main():
    desc = load_part_descriptions()
    sets = json.load(open(os.path.join(DATA, "sets.json")))
    rows = []
    for s in sets:
        for m in s.get("models", []):
            path = os.path.join(DATA, m["file"])
            if not os.path.exists(path):
                continue
            try:
                a = analyse(path, desc)
            except Exception as e:  # noqa: BLE001
                print("parse error", path, e)
                continue
            rows.append({"set": s["number"], "name": s["name"], "theme": s["theme"], "year": s["year"],
                         "file": m["file"], "bytes": m["bytes"], **a})
    if not rows:
        print("no models parsed")
        return
    cols = list(rows[0].keys())
    with open(os.path.join(DATA, "inventory.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    # ---- summary
    def q(vals, p):
        vals = sorted(vals)
        return vals[min(len(vals) - 1, int(p * len(vals)))]

    parts = [r["n_parts"] for r in rows]
    steps = [r["steps_total"] for r in rows]
    full = [r for r in rows if r["step_coverage"] == 1.0]
    some = [r for r in rows if r["steps_total"] > 0]
    L = []
    L.append("# OMR inventory\n")
    L.append("- sets: %d, model files: %d, parts (flat) total: %d" % (len({r['set'] for r in rows}), len(rows), sum(parts)))
    fine = [r for r in rows if r["fine_steps"]]
    L.append("- model files with any STEP: %d (%.1f%%); STEP in every submodel of >=4 parts: %d (%.1f%%); "
             "fine-grained (>=3 steps and <=8 parts/step): %d (%.1f%%)" % (
        len(some), 100 * len(some) / len(rows), len(full), 100 * len(full) / len(rows), len(fine), 100 * len(fine) / len(rows)))
    L.append("- parts per model: median %d, p10 %d, p90 %d, max %d" % (statistics.median(parts), q(parts, .1), q(parts, .9), max(parts)))
    sl = [s for s in steps if s]
    if sl:
        L.append("- steps per model (when present): median %d, p10 %d, p90 %d, max %d" % (statistics.median(sl), q(sl, .1), q(sl, .9), max(sl)))
        pps = [r["parts_per_step"] for r in rows if r["parts_per_step"] != ""]
        L.append("- parts per step: median %.1f, p90 %.1f" % (statistics.median(pps), q(pps, .9)))
    L.append("- submodels per model: median %d, max %d; nesting depth max %d" % (
        statistics.median(r["n_submodels"] for r in rows), max(r["n_submodels"] for r in rows), max(r["max_depth"] for r in rows)))
    if desc:
        ts = [r["technic_share"] for r in rows if r["technic_share"] != ""]
        L.append("- Technic part share: median %.2f; models with share > 0.5: %d; unknown part refs: %d; inline (unofficial) parts: %d" % (
            statistics.median(ts), sum(1 for t in ts if t > .5), sum(r["unknown_parts"] for r in rows), sum(r["inline_parts"] for r in rows)))
    L.append("\n## Themes (top level) — model files / with full STEP coverage / median parts\n")
    th = defaultdict(list)
    for r in rows:
        th[(r["theme"] or "?").split(" > ")[0]].append(r)
    L.append("| theme | files | full STEP | fine steps | median parts | median steps |")
    L.append("|---|---|---|---|---|---|")
    for t, rs in sorted(th.items(), key=lambda kv: -len(kv[1]))[:25]:
        st = [r["steps_total"] for r in rs if r["steps_total"]]
        L.append("| %s | %d | %d | %d | %d | %s |" % (t, len(rs), sum(1 for r in rs if r["step_coverage"] == 1.0),
                                                       sum(r["fine_steps"] for r in rs),
                                                       statistics.median(r["n_parts"] for r in rs), int(statistics.median(st)) if st else "-"))
    L.append("\n## Years\n")
    yr = Counter((r["year"] or "?")[:3] + "0s" for r in rows)
    L.append(", ".join("%s: %d" % kv for kv in sorted(yr.items())))
    open(os.path.join(DATA, "summary.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
