"""Check the chosen originals with BrickAgent / BrickNet.

Run with the BrickAgent environment:
    .venv-brick/bin/python check_originals.py --coverage     # are the parts known?
    .venv-brick/bin/python check_originals.py                # full check, writes data/originals_check.csv

For every original (data/originals/<file>/original.ldr) it reports
  - parts BrickNet does not know,
  - how many separate connected groups the parts form,
  - how many pairs of parts collide,
  - whether every group stays in place under gravity.
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
DATA = HERE / "data"


def read_lines(path: Path) -> list[list[str]]:
    return [t for t in (line.split() for line in path.read_text(errors="replace").splitlines()) if t and t[0] == "1"]


def stem_of(ref: str) -> str:
    return ref.lower().removesuffix(".dat")


def known(stem: str, cat, aliases) -> str | None:
    """BrickNet's stem for an LDraw part, or None."""
    if stem in aliases:
        stem = aliases[stem][0]
    return stem if stem in cat.stem_to_id else None


def coverage(rows):
    from bricknet.data import load_aliases, load_catalog

    cat, aliases = load_catalog(), load_aliases()
    out, missing_all = [], Counter()
    for r in rows:
        lines = read_lines(DATA / "originals" / r["file"] / "original.ldr")
        missing = Counter(stem_of(t[14]) for t in lines if known(stem_of(t[14]), cat, aliases) is None)
        missing_all.update(missing)
        out.append((r, len(lines), missing))
    return out, missing_all


def unmirror(t: list[str]) -> tuple[list[str], bool]:
    """A placement with a mirroring matrix, rewritten as a plain rotation (right for parts that are their own
    mirror image left to right, which is what model authors use mirroring for)."""
    m = np.array(t[5:14], dtype=float).reshape(3, 3)
    if np.linalg.det(m) >= 0:
        return t, False
    m = m @ np.diag([-1.0, 1.0, 1.0])
    return t[:5] + [f"{v:.6f}".rstrip("0").rstrip(".") or "0" for v in m.ravel()] + t[14:], True


def full_check(path: Path, max_displacement: float = 3.0, strip_unknown: bool = False) -> dict:
    from bricknet.collision import colliding_pairs
    from bricknet.data import load_aliases
    from bricknet.data import load_catalog as _lc
    from bricknet.graph import parse_ldr
    from brickagent.model import Placed
    from brickagent.physics import _simulate

    lines = read_lines(path)
    if strip_unknown:
        cat0, al0 = _lc(), load_aliases()
        lines = [t for t in lines if known(stem_of(t[14]), cat0, al0)]
    fixed = [unmirror(t) for t in lines]
    mirrored = sum(f for _, f in fixed)
    text = "\n".join(" ".join(t) for t, _ in fixed)
    graph = parse_ldr(text)
    n = len(graph.part_ids)
    sizes = [len(c) for c in graph.components]
    mats = graph.transforms
    pairs = colliding_pairs(graph.part_ids, mats)
    from bricknet.data import load_catalog

    stems = load_catalog().id_to_stem
    flat = [
        Placed(stems[pid], c, tuple(m[:3, :3].ravel()), tuple(m[:3, 3]), (f"part[{i}]",))
        for i, (pid, c, m) in enumerate(zip(graph.part_ids, graph.colors, mats))
    ]
    res = {
        "n": n,
        "groups": len(sizes),
        "largest": sizes[0] if sizes else 0,
        "group_sizes": sizes[:12],
        "mirrored": mirrored,
        "collisions": None if pairs is None else len(pairs),
        "collision_kinds": [],
        "moved_groups": None,
        "moved_parts": None,
        "max_move": None,
    }
    if pairs:
        kinds = Counter(" <> ".join(sorted((flat[a].stem, flat[b].stem))) for a, b in pairs)
        res["collision_kinds"] = kinds.most_common(8)
    try:
        motion, witnesses, heights, lowest, floor = _simulate(flat, graph.components, max_displacement=max_displacement)
        moved = np.flatnonzero(motion > max_displacement)
        res["moved_groups"] = int(len(moved))
        res["moved_parts"] = int(sum(len(graph.components[j]) for j in moved))
        res["max_move"] = round(float(motion.max()), 2)
        res["main_moved"] = bool(motion[0] > max_displacement)
        res["moved_sizes"] = [len(graph.components[j]) for j in moved][:12]
    except Exception as e:  # noqa: BLE001
        res["sim_error"] = f"{type(e).__name__}: {e}"[:300]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coverage", action="store_true")
    ap.add_argument("--list", default=str(DATA / "originals_final.csv"))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--out", default=str(DATA / "originals_check.csv"))
    ap.add_argument("--strip-unknown", action="store_true", help="check what is left after taking out unknown parts")
    args = ap.parse_args()
    rows = [r for r in csv.DictReader(open(args.list)) if r.get("decision", "whole") in ("whole", "cut")]
    if args.only:
        rows = [r for r in rows if r["file"] in args.only]

    cov, missing_all = coverage(rows)
    if args.coverage:
        ok = sum(1 for _, _, m in cov if not m)
        print(f"{len(cov)} originals; all parts known: {ok}; with unknown parts: {len(cov) - ok}")
        print(f"unknown part kinds: {len(missing_all)}; unknown placements: {sum(missing_all.values())}")
        for stem, k in missing_all.most_common(60):
            print(f"  {stem:16s} x{k}")
        hist = Counter(min(len(m), 6) for _, _, m in cov)
        print("originals by number of unknown part kinds (6 = 6+):", sorted(hist.items()))
        json.dump(
            {r["file"]: dict(m) for r, _, m in cov if m},
            open(DATA / "originals_unknown_parts.json", "w"),
            indent=1,
        )
        return

    out = []
    for r, n, missing in cov:
        row = {"file": r["file"], "kind": r["kind"], "name": r["name"], "n_orig": n,
               "unknown_kinds": len(missing), "unknown_parts": sum(missing.values())}
        if missing:
            row["unknown_list"] = " ".join(f"{s}x{k}" for s, k in missing.items())
        if not missing or args.strip_unknown:
            try:
                res = full_check(DATA / "originals" / r["file"] / "original.ldr", strip_unknown=args.strip_unknown)
                row.update({k: (json.dumps(v) if isinstance(v, (list, tuple)) else v) for k, v in res.items()})
            except Exception as e:  # noqa: BLE001
                row["error"] = f"{type(e).__name__}: {e}"[:300]
        out.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    cols = []
    for row in out:
        cols += [k for k in row if k not in cols]
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    print("wrote", args.out, file=sys.stderr)


if __name__ == "__main__":
    main()
