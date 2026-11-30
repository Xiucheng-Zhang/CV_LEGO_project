"""Final originals after the BrickAgent check.

Run with the BrickAgent environment, after brick_groups.py:
    .venv-brick/bin/python finalize_originals.py

Input
    data/pool_brick_groups.json     usable candidates (all parts known to BrickNet, stickers taken out) and their groups
    CUT below                       groups that are a separate thing standing beside the model (decided from pictures)
Output, per candidate
    data/originals/<file>/final.ldr     the original shown to the agent
    data/originals/<file>/final.json    part counts, and "set": the inventory in BRICKAGENT_SET form
and the list
    data/originals_final.csv        (the list before this step is kept as data/originals_final_v1.csv)
"""

import collections
import csv
import json
import math
import os
import shutil

import check_originals as C

LO, HI, PER_SET = 100, 400, 2
KINDS = ["truck", "building", "train", "spaceship", "figure", "car", "plane", "space vehicle", "helicopter",
         "landmark", "boat", "portrait"]
CAP = {"figure": 12, "portrait": 5}  # look-alike kinds must not take over

# Groups cut away: file -> group numbers in data/pool_brick_groups.json (0 is the largest group).
CUT = {
    "60017-1": [1],                         # the vehicle carried on the flatbed
    "5766-1": [1, 2],                       # tree and canoe beside the cabin
    "31048-1": [1],                         # moose beside the lodge
    "31025-1_Mountaintop-Lockout": [1, 2],  # small object lying beside the base
    "10037-1": [32],                        # one round plate lying off the baseplate
    "6355-1": [1],                          # saddle lying beside
    "733-1_Laboratory": [1],                # small vehicle standing beside the building
}

# Left out because another original is the same thing: file -> the one that stays.
TWIN = {
    "10156-1": "3442-1",   # LEGO Truck = LEGOLAND California Truck in other colours (same parts in the same places)
    "6696-1": "6695-1",    # Exxon Fuel Tanker = Shell Tanker in other colours
    "21008-1": "21031-1",  # the smaller of the two Burj Khalifa models
}


def spread(items, k):
    if k >= len(items):
        return list(items)
    if k == 1:
        return [items[len(items) // 2]]
    return [items[round(j * (len(items) - 1) / (k - 1))] for j in range(k)]


def main():
    from bricknet.data import load_aliases, load_catalog

    cat, al = load_catalog(), load_aliases()
    groups = json.load(open(C.DATA / "pool_brick_groups.json"))
    meta = {r["file"]: r for r in csv.DictReader(open(C.DATA / "pool_budget_main.csv"))}
    no_name = collections.Counter()
    rows = []
    for f, g in groups.items():
        drop = {i for k in CUT.get(f, []) for i in g["groups"][k]["lines"]}
        lines = [t.split() for i, t in enumerate(g["text"]) if i not in drop]
        d = C.DATA / "originals" / f
        with open(d / "final.ldr", "w") as out:
            out.write("0 %s %s\n0 Name: main.ldr\n0 Author: cut from the LDraw OMR file (CC BY 4.0)\n" % (g["set"], g["name"]))
            out.writelines(" ".join(t) + "\n" for t in lines)
        inv = collections.defaultdict(collections.Counter)
        for t in lines:
            stem = C.known(C.stem_of(t[14]), cat, al)
            name = cat.code_to_color.get(int(t[1]))
            if name is None:
                no_name[t[1]] += 1
                name = t[1]
            inv[stem][name] += 1
        json.dump({"set_number": g["set"], "name": g["name"], "kind": g["kind"], "n": len(lines),
                   "stickers_removed": g["stickers_removed"], "parts_cut_as_separate": len(drop),
                   "set": {s: dict(c) for s, c in sorted(inv.items())}}, open(d / "final.json", "w"), indent=1)
        m = meta[f]
        rows.append(dict(m, decision="cut" if (m["decision"] == "cut" or drop) else "whole", n_orig=len(lines),
                         n_kinds_orig=sum(len(c) for c in inv.values()), groups=len(g["groups"]) - len(CUT.get(f, []))))
    print("usable candidates", len(rows), "| colour codes without a BrickNet name:", dict(no_name))

    ok = [r for r in rows if LO <= r["n_orig"] <= HI and r["file"] not in TWIN]
    picked = []
    for kind in KINDS:
        per_set = collections.defaultdict(list)
        for r in ok:
            if r["kind"] == kind:
                per_set[r["set"]].append(r)
        cand = []
        for g in per_set.values():  # at most PER_SET per set: its smallest and its largest
            g.sort(key=lambda r: r["n_orig"])
            cand += [g[0]] if len(g) == 1 else [g[0], g[-1]]
        cand.sort(key=lambda r: r["n_orig"])
        take = spread(cand, min(len(cand), CAP.get(kind, 10 ** 6)))
        picked += take
        print("  %-14s usable %3d  after max %d per set %3d  picked %2d" % (kind, sum(r["kind"] == kind for r in ok), PER_SET, len(cand), len(take)))
    print("  kinds left out (too few):", dict(collections.Counter(r["kind"] for r in ok if r["kind"] not in KINDS)))
    for r in picked:
        r["limit_half"], r["limit_quarter"], r["limit_eighth"] = (math.ceil(r["n_orig"] / d) for d in (2, 4, 8))
    final = C.DATA / "originals_final.csv"
    if not (C.DATA / "originals_final_v1.csv").exists():
        shutil.copy(final, C.DATA / "originals_final_v1.csv")
    old = {r["file"] for r in csv.DictReader(open(C.DATA / "originals_final_v1.csv"))}
    cols = list(csv.DictReader(open(C.DATA / "originals_final_v1.csv")).fieldnames) + ["groups"]
    with open(final, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(picked)
    v = sorted(r["n_orig"] for r in picked)
    new = {r["file"] for r in picked}
    print("picked %d | sets %d | parts min %d median %d max %d | 100-149: %d, 150-249: %d, 250+: %d"
          % (len(picked), len({r["set"] for r in picked}), v[0], v[len(v) // 2], v[-1],
             sum(x < 150 for x in v), sum(150 <= x < 250 for x in v), sum(x >= 250 for x in v)))
    print("kept from the earlier 150: %d | new: %d | left the list: %d" % (len(new & old), len(new - old), len(old - new)))
    print("one group for BrickNet: %d | whole %d, cut %d" % (sum(r["groups"] == 1 for r in picked),
          sum(r["decision"] == "whole" for r in picked), sum(r["decision"] == "cut" for r in picked)))
    open(C.DATA / "originals_final_new.txt", "w").write("\n".join(sorted((new - old) | (set(CUT) & new))) + "\n")
    open(C.DATA / "originals_final_all.txt", "w").write("\n".join(sorted(new)) + "\n")


if __name__ == "__main__":
    main()
