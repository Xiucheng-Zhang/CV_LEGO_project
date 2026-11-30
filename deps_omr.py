"""Dependency structure of an OMR build, from part bounding boxes and the official STEP order.

For every placed part (submodels expanded in instruction order, inline unofficial parts kept as single parts):
  supporters   earlier parts whose top meets its bottom (or whose bottom meets its top: hanging) with xz overlap
  enclosure    how many of its 4 lateral sides touch an earlier part at the same height (slot fit)
  bridging     >= 2 supporters that do not touch each other (the lintel case)
  cover_step   first later step with a part above its footprint (it can no longer be lifted out)
  buried       covered and enclosed on all 4 sides at the end
Precedence DAG: supporter -> part (support) and part -> coverer (must be inserted before it is covered).
Model metrics: DAG depth, forced-pair fraction (pairs whose order is fixed by the DAG), bridging / slot /
covered / buried fractions, and the number of peeling rounds a six-direction disassembly needs.
Coordinates: LDraw, converted so that +y is up.  Boxes are body boxes (studs removed), so stacked parts touch.

Usage:
  python3 -I deps_omr.py --model data/mpd/31xxx-1/31xxx-1.mpd [--verbose]   one model, per-part detail
  python3 -I deps_omr.py --candidates        all of data/candidates.csv -> data/dependency_metrics_stud.csv
  --contact box                              original box-contact rule (-> data/dependency_metrics.csv)
"""
import argparse
import csv
import json
import os
import re
import statistics
import sys
import time
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ldraw_geom import PartLibrary, _mat, apply, compose, transform_box, merge, box_of_points  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
TOL = 1.0   # LDU, lateral face contact
VTOL = 2.5  # vertical faces may be slightly apart (part modelling)
VPEN = 4.5  # or interpenetrate by up to a stud height (anti-studs, bars, clips)


def vcontact_ok(top_of_lower, bottom_of_upper):
    """lower part's top vs upper part's bottom: touching within tolerance or shallow interpenetration."""
    d = top_of_lower - bottom_of_upper
    return -VTOL <= d <= VPEN
PART_LIKE = re.compile(r"part|primitive|shortcut", re.I)


# ----------------------------------------------------------------------------- MPD parsing
def read_blocks(path):
    """FILE blocks in order: {name, lines:[tokens], steps, geom, org}. A STEP is a line ['0','STEP']."""
    blocks, cur, order = {}, None, []
    for raw in open(path, encoding="utf-8", errors="replace"):
        tok = raw.split()
        if not tok:
            continue
        if tok[0] == "0":
            if len(tok) >= 2 and tok[1].upper() == "FILE":
                name = " ".join(tok[2:]).lower()
                cur = blocks.setdefault(name, {"name": name, "lines": [], "geom": 0, "org": ""})
                if name not in order:
                    order.append(name)
            elif len(tok) >= 2 and tok[1].upper() == "NOFILE":
                cur = None
            elif cur is not None and len(tok) >= 2 and tok[1].upper() in ("STEP", "ROTSTEP"):
                cur["lines"].append(("STEP", None))
            elif cur is not None and len(tok) >= 3 and tok[1].upper() == "!LDRAW_ORG" and not cur["org"]:
                cur["org"] = tok[2]
        elif tok[0] == "1" and len(tok) >= 15:
            if cur is None:
                cur = blocks.setdefault("__main__", {"name": "__main__", "lines": [], "geom": 0, "org": ""})
                order.append("__main__")
            cur["lines"].append(("REF", tok))
        elif tok[0] in ("2", "3", "4", "5") and cur is not None:
            cur["geom"] += 1
            cur["lines"].append(("GEOM", tok))
    return [blocks[n] for n in order]


class Model:
    def __init__(self, path, lib):
        self.lib = lib
        self.blocks = read_blocks(path)
        self.by_name = {b["name"]: b for b in self.blocks}
        self._inline = {}
        self._inline_box = {}

    def block_for(self, ref):
        ref = ref.lower().replace("\\", "/")
        return self.by_name.get(ref) or self.by_name.get(ref.rsplit("/", 1)[-1])

    def is_inline_part(self, b):
        if b["name"] in self._inline:
            return self._inline[b["name"]]
        self._inline[b["name"]] = True  # provisional, breaks reference cycles
        if b["name"].endswith(".dat") or b["geom"] > 0 or PART_LIKE.search(b["org"] or ""):
            res = True
        else:
            refs = [kt[1] for kt in b["lines"] if kt[0] == "REF"]

            def partish(tok):
                ref = " ".join(tok[14:])
                child = self.block_for(ref)
                if child is not None:
                    return not self.is_inline_part(child)
                path = self.lib.resolve(ref)
                return path is not None and (os.sep + "parts" + os.sep) in path and not self.lib.is_stud(ref)
            res = bool(refs) and not any(partish(t) for t in refs)
        self._inline[b["name"]] = res
        return res

    def inline_box(self, b, stack=frozenset()):
        """Body box of an inline part block in its local coordinates."""
        if b["name"] in self._inline_box:
            return self._inline_box[b["name"]]
        box = None
        for kind, tok in b["lines"]:
            if kind == "REF":
                ref = " ".join(tok[14:])
                M, t = _mat(tok)
                child = self.block_for(ref)
                if child is not None and child["name"] not in stack:
                    sub = self.inline_box(child, stack | {child["name"]})
                else:
                    sub, _ = self.lib.boxes_for(ref)
                    if self.lib.is_stud(ref):
                        sub = None
                box = merge(box, transform_box(sub, M, t))
            elif kind == "GEOM":
                n = {"2": 2, "3": 3, "4": 4, "5": 2}[tok[0]]
                try:
                    pts = [tuple(map(float, tok[2 + 3 * k: 5 + 3 * k])) for k in range(n)]
                except ValueError:
                    continue
                box = merge(box, box_of_points(pts))
        self._inline_box[b["name"]] = box
        return box

    def linearize(self):
        """Placed parts in instruction order: dicts with box (x0,y0,z0,x1,y1,z1; +y up), step, stem, instance."""
        parts, state = [], {"step": 0, "inst": 0}
        I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

        def expand(block, M, t, inst, stack):
            for kind, tok in block["lines"]:
                if kind == "STEP":
                    state["step"] += 1
                elif kind == "REF":
                    ref = " ".join(tok[14:])
                    Mc, tc = _mat(tok)
                    Mw, tw = compose(M, t, Mc, tc)
                    child = self.block_for(ref)
                    if child is not None and not self.is_inline_part(child):
                        if child["name"] in stack:
                            continue
                        state["inst"] += 1
                        expand(child, Mw, tw, state["inst"], stack | {child["name"]})
                        continue
                    if child is not None:
                        local = self.inline_box(child)
                        stem = "inline:" + child["name"]
                    else:
                        if self.lib.is_stud(ref) or (self.lib.resolve(ref) or "").find(os.sep + "p" + os.sep) >= 0:
                            continue  # bare primitive in a model: not a part
                        local, _ = self.lib.boxes_for(ref)
                        stem = ref.lower().rsplit("/", 1)[-1]
                    if local is None:
                        parts.append({"stem": stem, "box": None, "step": state["step"], "inst": inst, "color": tok[1],
                                      "axis_aligned": True, "upright": True})
                        continue
                    b = transform_box(local, Mw, tw)
                    # LDraw y points down; flip so +y is up
                    box = (b[0], -b[4], b[2], b[3], -b[1], b[5])
                    flat = [abs(v) for row in Mw for v in row]
                    axis_aligned = all(abs(v) < 1e-3 or abs(v - 1) < 1e-3 for v in flat)
                    upright = abs(abs(Mw[1][1]) - 1) < 1e-3  # part's own y axis still vertical
                    parts.append({"stem": stem, "box": box, "step": state["step"], "inst": inst, "color": tok[1],
                                  "axis_aligned": axis_aligned, "upright": upright, "M": Mw, "t": tw,
                                  "ref": ref, "inline_block": child["name"] if child is not None else None})
            if block["lines"] and block["lines"][-1][0] != "STEP":
                state["step"] += 1  # implicit final step

        expand(self.blocks[0], I, (0.0, 0.0, 0.0), 0, {self.blocks[0]["name"]})
        return parts


# ----------------------------------------------------------------------------- relations
def ov(a0, a1, b0, b1):
    return min(a1, b1) - max(a0, b0)


_STUDLIBS = {}


def _studlib(lib):
    import ldraw_studs
    if lib is None:
        lib = _STUDLIBS.get("default_lib") or _STUDLIBS.setdefault("default_lib", PartLibrary())
    if id(lib) not in _STUDLIBS:
        _STUDLIBS[id(lib)] = ldraw_studs.StudLibrary(lib)
    return _STUDLIBS[id(lib)]


def analyse(parts, verbose=False, contact="stud", lib=None):
    """contact="stud": who is attached to whom comes from stud geometry (ldraw_studs), so side studs count and two
    boxes that merely touch do not.  contact="box": the original rule, vertical face contact with footprint overlap.
    Either way p["sup"] / p["hang"] / p["lat"] list the EARLIER parts p is attached to (it sits on them / hangs
    under them / is pressed on sideways) and p["con"] maps every attached part to the direction p comes from."""
    P = [p for p in parts if p["box"] is not None]
    n = len(P)
    for i, p in enumerate(P):
        p["i"] = i
        p["sup"], p["hang"], p["sides"], p["cover_step"], p["coverers"] = [], [], set(), None, []
        p["lat"], p["con"] = [], {}
    if contact == "stud":
        import ldraw_studs
        con = ldraw_studs.connections(P, _studlib(lib))
        for i, p in enumerate(P):
            p["con"] = dict(con[i])
            for j in sorted(con[i]):
                if j < i:
                    d = con[i][j]
                    (p["sup"] if d == (0, 1, 0) else p["hang"] if d == (0, -1, 0) else p["lat"]).append(j)
    # pairwise relations, q earlier than p (by list order)
    for i in range(n):
        p = P[i]
        x0, y0, z0, x1, y1, z1 = p["box"]
        for j in range(i):
            q = P[j]
            qx0, qy0, qz0, qx1, qy1, qz1 = q["box"]
            ox, oz, oy = ov(x0, x1, qx0, qx1), ov(z0, z1, qz0, qz1), ov(y0, y1, qy0, qy1)
            if ox > TOL and oz > TOL:
                if contact == "box":
                    if vcontact_ok(qy1, y0):
                        p["sup"].append(j)      # p sits on q
                        p["con"][j], q["con"][i] = (0, 1, 0), (0, -1, 0)
                    elif vcontact_ok(y1, qy0):
                        p["hang"].append(j)     # p attached under q
                        p["con"][j], q["con"][i] = (0, -1, 0), (0, 1, 0)
                if y0 >= qy1 - VPEN:            # p above q's footprint: q can no longer be lifted
                    if q["cover_step"] is None:
                        q["cover_step"] = p["step"]
                    q["coverers"].append(i)
            if oy > TOL:
                if oz > TOL:
                    if abs(qx1 - x0) <= TOL:
                        p["sides"].add("-x")
                    if abs(qx0 - x1) <= TOL:
                        p["sides"].add("+x")
                if ox > TOL:
                    if abs(qz1 - z0) <= TOL:
                        p["sides"].add("-z")
                    if abs(qz0 - z1) <= TOL:
                        p["sides"].add("+z")
    # bridging: >=2 supporters that do not touch each other
    def touch(a, b):
        A, B = P[a]["box"], P[b]["box"]
        g = max(max(B[0] - A[3], A[0] - B[3]), max(B[1] - A[4], A[1] - B[4]), max(B[2] - A[5], A[2] - B[5]))
        return g <= TOL
    ymin = min(p["box"][1] for p in P) if P else 0
    linked = set()
    for p in P:
        s = p["sup"] + p["hang"] + p["lat"]
        p["bridge"] = len(s) >= 2 and any(not touch(a, b) for k, a in enumerate(s) for b in s[k + 1:])
        p["buried"] = p["cover_step"] is not None and len(p["sides"]) == 4
        if s:
            linked.add(p["i"])
            linked.update(s)
    for p in P:
        p["ground"] = p["box"][1] <= ymin + VTOL
        p["floating"] = p["i"] not in linked and not p["ground"]
    # precedence DAG: supporters -> p ; p -> coverers.  Edges go forward in time.
    children = [set() for _ in range(n)]
    for p in P:
        for j in p["sup"] + p["hang"] + p["lat"]:
            children[j].add(p["i"])
        for c in p["coverers"]:
            children[p["i"]].add(c)
    depth = [0] * n
    reach = [0] * n
    for i in range(n - 1, -1, -1):
        r = 0
        for c in children[i]:
            r |= reach[c] | (1 << c)
            depth[i] = max(depth[i], depth[c] + 1)
        reach[i] = r
    forced = sum(bin(r).count("1") for r in reach)
    pairs = n * (n - 1) // 2
    # six-direction disassembly on the final structure (body boxes; stud contact blocks lateral sliding)
    DIRS = ("+x", "-x", "+y", "-y", "+z", "-z")
    blockers = [{d: [] for d in DIRS} for _ in range(n)]   # blockers[i][d] = parts that block i moving along d
    vcontact = [[] for _ in range(n)]                       # parts in vertical (stud) contact with i
    for i in range(n):
        x0, y0, z0, x1, y1, z1 = P[i]["box"]
        for j in range(i):
            qx0, qy0, qz0, qx1, qy1, qz1 = P[j]["box"]
            ox, oy, oz = ov(x0, x1, qx0, qx1), ov(y0, y1, qy0, qy1), ov(z0, z1, qz0, qz1)
            if ox > TOL and oz > TOL:
                if qy0 >= y1 - VPEN:
                    blockers[i]["+y"].append(j); blockers[j]["-y"].append(i)
                if qy1 <= y0 + VPEN:
                    blockers[i]["-y"].append(j); blockers[j]["+y"].append(i)
                if vcontact_ok(qy1, y0) or vcontact_ok(y1, qy0):
                    vcontact[i].append(j); vcontact[j].append(i)
            if oy > TOL and oz > TOL:
                if qx0 >= x1 - TOL:
                    blockers[i]["+x"].append(j); blockers[j]["-x"].append(i)
                if qx1 <= x0 + TOL:
                    blockers[i]["-x"].append(j); blockers[j]["+x"].append(i)
            if oy > TOL and ox > TOL:
                if qz0 >= z1 - TOL:
                    blockers[i]["+z"].append(j); blockers[j]["-z"].append(i)
                if qz1 <= z0 + TOL:
                    blockers[i]["-z"].append(j); blockers[j]["+z"].append(i)
    cnt = [{d: len(blockers[i][d]) for d in DIRS} for i in range(n)]
    vc = [len(vcontact[i]) for i in range(n)]
    rev = [[] for _ in range(n)]      # rev[j] = [(i, d)] : removing j frees direction d of i
    for i in range(n):
        for d in DIRS:
            for j in blockers[i][d]:
                rev[j].append((i, d))

    def free(i):
        for d in DIRS:
            if cnt[i][d] == 0 and (d in ("+y", "-y") or vc[i] == 0):
                return True
        return False

    alive = set(range(n))
    rounds, stuck = 0, 0
    while alive:
        removable = [i for i in alive if free(i)]
        if not removable:
            stuck = len(alive)
            break
        for j in removable:
            alive.discard(j)
            for i, d in rev[j]:
                cnt[i][d] -= 1
            for i in vcontact[j]:
                vc[i] -= 1
        rounds += 1
    steps = max((p["step"] for p in P), default=0) + 1
    covered = [p for p in P if p["cover_step"] is not None]
    delays = [p["cover_step"] - p["step"] for p in covered]
    m = {
        "n_parts": n, "n_steps": steps, "missing_box": len(parts) - n,
        "dag_depth": max(depth) + 1 if n else 0,
        "depth_ratio": round((max(depth) + 1) / n, 3) if n else 0,
        "forced_pair_frac": round(forced / pairs, 3) if pairs else 0,
        "multi_support_frac": round(sum(1 for p in P if len(p["sup"] + p["hang"] + p["lat"]) >= 2) / n, 3) if n else 0,
        "bridge_frac": round(sum(1 for p in P if p["bridge"]) / n, 3) if n else 0,
        "slot_frac": round(sum(1 for p in P if len(p["sides"]) >= 2) / n, 3) if n else 0,
        "covered_frac": round(len(covered) / n, 3) if n else 0,
        "buried_frac": round(sum(1 for p in P if p["buried"]) / n, 3) if n else 0,
        "cover_delay_median": statistics.median(delays) if delays else "",
        "floating_frac": round(sum(1 for p in P if p["floating"]) / n, 3) if n else 0,
        "ground_frac": round(sum(1 for p in P if p["ground"]) / n, 3) if n else 0,
        "disassembly_rounds": rounds, "rounds_ratio": round(rounds / n, 3) if n else 0, "stuck": stuck,
        "angled_frac": round(sum(1 for p in P if not p["axis_aligned"]) / n, 3) if n else 0,
        "snot_frac": round(sum(1 for p in P if not p["upright"]) / n, 3) if n else 0,
    }
    if verbose:
        for p in P:
            print("%3d step%3d %-14s sup=%s hang=%s lat=%s sides=%s bridge=%d cover@%s buried=%d" % (
                p["i"], p["step"], p["stem"][:14], p["sup"], p["hang"], p["lat"], "".join(sorted(p["sides"])) or "-",
                p["bridge"], p["cover_step"], p["buried"]))
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model")
    ap.add_argument("--candidates", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--contact", default="stud", choices=["stud", "box"])
    args = ap.parse_args()
    lib = PartLibrary()
    if args.model:
        parts = Model(args.model, lib).linearize()
        m = analyse(parts, verbose=args.verbose, contact=args.contact, lib=lib)
        print(json.dumps(m, indent=1))
        lib.save()
        return
    rows = list(csv.DictReader(open(os.path.join(DATA, "candidates.csv"))))
    out = []
    t0 = time.time()
    for k, r in enumerate(rows):
        try:
            parts = Model(os.path.join(DATA, r["file"]), lib).linearize()
            m = analyse(parts, contact=args.contact, lib=lib)
        except Exception as e:  # noqa: BLE001
            print("error", r["file"], e)
            continue
        out.append({"set": r["set"], "name": r["name"], "theme": r["theme"], "year": r["year"], "file": r["file"], **m})
        if (k + 1) % 50 == 0:
            print("%d/%d  %.0fs" % (k + 1, len(rows), time.time() - t0), flush=True)
            lib.save()
    lib.save()
    cols = list(out[0].keys())
    name = "dependency_metrics.csv" if args.contact == "box" else "dependency_metrics_stud.csv"
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    print("wrote", len(out), "rows; missing parts:", sorted(lib.missing)[:15])


if __name__ == "__main__":
    main()
