"""Connected groups of every usable candidate, as BrickNet sees them.

Run with the BrickAgent environment:
    .venv-brick/bin/python brick_groups.py

A candidate is usable when BrickNet knows all its parts (stickers aside) and it has 100-400 parts.
Writes
    data/pool_brick_groups.json                 per candidate: the lines kept, and each group (line numbers, part names, place)
    data/originals/<file>/brickcheck.ldr        the original with every part outside the largest group in magenta (26)
and prints the candidates that are not one group.
"""

import csv
import json
import os
import sys
import warnings
from collections import Counter

import numpy as np

import check_originals as C

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LO, HI = 100, 400


def is_sticker(stem: str, lib, cache={}) -> bool:
    if stem not in cache:
        c = lib.canonical(stem + ".dat")
        p = lib.resolve(c) if c else None
        first = open(p, errors="replace").readline()[2:].strip().lstrip("~=_ ").lower() if p and os.path.exists(p) else ""
        cache[stem] = first.startswith("sticker")
    return cache[stem]


def main():
    from bricknet.data import load_aliases, load_catalog
    from bricknet.graph import parse_ldr
    from ldraw_geom import PartLibrary

    cat, al, lib = load_catalog(), load_aliases(), PartLibrary()
    rows = [r for r in csv.DictReader(open(C.DATA / "pool_budget_main.csv")) if r["decision"] in ("whole", "cut")]
    out = {}
    for r in rows:
        lines = C.read_lines(C.DATA / "originals" / r["file"] / "original.ldr")
        unknown = [C.stem_of(t[14]) for t in lines if C.known(C.stem_of(t[14]), cat, al) is None]
        if any(not is_sticker(s, lib) for s in unknown):
            continue  # a part the agent could not use
        lines = [t for t in lines if C.known(C.stem_of(t[14]), cat, al)]
        if not LO <= len(lines) <= HI:
            continue
        g = parse_ldr("\n".join(" ".join(C.unmirror(t)[0]) for t in lines))
        stems = [cat.id_to_stem[p] for p in g.part_ids]
        pos = g.transforms[:, :3, 3]
        lo, hi = pos.min(0), pos.max(0)
        main_lo, main_hi = pos[list(g.components[0])].min(0), pos[list(g.components[0])].max(0)
        groups = []
        for c in g.components:
            c = sorted(c)
            p = pos[c]
            names = Counter(cat.id_to_name[cat.stem_to_id[stems[i]]] for i in c)
            centre = p.mean(0)
            inside = bool(((centre >= main_lo - 1) & (centre <= main_hi + 1))[[0, 2]].all())
            groups.append({"lines": c, "n": len(c), "names": names.most_common(6),
                           "centre": [round(float(v), 1) for v in centre], "over_main_footprint": inside})
        out[r["file"]] = {"kind": r["kind"], "name": r["name"], "set": r["set"], "decision": r["decision"],
                          "n": len(lines), "stickers_removed": len(unknown), "groups": groups,
                          "text": [" ".join(t) for t in lines]}
        if len(groups) > 1:
            outside = {i for grp in groups[1:] for i in grp["lines"]}
            with open(C.DATA / "originals" / r["file"] / "brickcheck.ldr", "w") as f:
                f.write("0 check\n0 Name: main.ldr\n")
                for i, t in enumerate(lines):
                    t = list(t)
                    if i in outside:
                        t[1] = "26"
                    f.write(" ".join(t) + "\n")
    json.dump(out, open(C.DATA / "pool_brick_groups.json", "w"))
    multi = [f for f, v in out.items() if len(v["groups"]) > 1]
    print(len(out), "usable candidates;", len(multi), "not one group", file=sys.stderr)
    for f in multi:
        print(f)


if __name__ == "__main__":
    main()
