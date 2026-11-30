"""Stud connections read from part shape.

Every LDraw part file places stud primitives (stud.dat, stud2.dat, ... possibly through stud groups and sub-files) with
a position and an orientation.  A stud grows along the primitive's local -y, so the part definition itself says where
each stud is and which way it points, for upright studs and for side studs (headlight bricks, brackets) alike.

Two placed parts are connected when a stud of one enters the body box of the other through the face it points at,
and that face is the other part's underside.
The stud axis is then the only direction along which the two can be pressed together, which gives, per connection,
the direction the later part has to come FROM.  Coordinates as in deps_omr: LDraw units, +y up.

  studlib = StudLibrary(part_library)
  con = connections(P, studlib)      con[i][j] = direction part i comes from to mate with j, e.g. (0, 1, 0) = from
                                     above; None when the stud is not along a main axis (angled build)
Usage:  python3 -I ldraw_studs.py data/mpd/6741-1/6741-1_Jet.mpd        per-part connections, box contact vs studs
        python3 -I ldraw_studs.py --selected                             agreement over data/selected.csv
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ldraw_geom import _mat, apply  # noqa: E402

# Real (male) studs.  Everything else named stud*/stug* is an underside tube, a Duplo/Scala/Quatro stud or a helper.
MALE = {"stud.dat", "stud2.dat", "stud2a.dat", "stud6.dat", "stud6a.dat", "stud9.dat", "stud10.dat", "stud13.dat",
        "stud15.dat", "stud17.dat", "stud17a.dat", "stud26.dat", "studa.dat", "studel.dat", "studh.dat",
        "studhl.dat", "studhr.dat", "studp01.dat", "studx.dat", "studxa.dat"}
STUD_H = 4.0     # LDU
FACE_BEHIND, FACE_AHEAD = 4.5, 2.5   # same slack as deps_omr.vcontact_ok (VPEN, VTOL)
NAMES = {(0, 1, 0): "above", (0, -1, 0): "below", (1, 0, 0): "+x", (-1, 0, 0): "-x", (0, 0, 1): "+z", (0, 0, -1): "-z"}


def _base(ref):
    return ref.lower().replace("\\", "/").rsplit("/", 1)[-1]


class StudLibrary:
    def __init__(self, lib):
        self.lib, self.cache = lib, {}

    def studs(self, ref, stack=frozenset()):
        """[(base point, axis)] in the file's own LDraw coordinates (y down)."""
        key = _base(ref)
        if key in self.cache:
            return self.cache[key]
        out, path = [], self.lib.resolve(ref)
        if path is not None and key not in stack:
            for raw in open(path, encoding="utf-8", errors="replace"):
                tok = raw.split()
                if len(tok) < 15 or tok[0] != "1":
                    continue
                child, (M, t) = " ".join(tok[14:]), _mat(tok)
                cb = _base(child)
                if cb in MALE:
                    out.append((t, tuple(-M[r][1] for r in range(3))))
                elif cb.startswith("stud"):
                    continue
                else:                                   # stud groups (stug*), sub-parts, other primitives
                    for b, a in self.studs(child, stack | {key}):
                        out.append((apply(M, t, b), tuple(sum(M[r][k] * a[k] for k in range(3)) for r in range(3))))
        self.cache[key] = out
        return out

    def world(self, p):
        """Studs of a placed part (dict from deps_omr.Model.linearize) in world coordinates, +y up, unit axes."""
        if not p.get("ref") or p.get("inline_block") or p.get("M") is None:
            return []
        out = []
        for b, a in self.studs(p["ref"]):
            w = apply(p["M"], p["t"], b)
            ax = [sum(p["M"][r][k] * a[k] for k in range(3)) for r in range(3)]
            n = sum(v * v for v in ax) ** 0.5
            if n < 1e-6:
                continue
            out.append(((w[0], -w[1], w[2]), (ax[0] / n, -ax[1] / n, ax[2] / n)))
        return out


def _main_axis(ax):
    for k in range(3):
        if abs(abs(ax[k]) - 1) < 1e-3:
            return k, (1 if ax[k] > 0 else -1)
    return None


def enters(base, ax, box):
    """Does a stud (base point, unit axis) plug into this body box?  Returns the rounded axis, None-axis for an
    angled stud, or False."""
    mid = [base[k] + 0.5 * STUD_H * ax[k] for k in range(3)]
    if not all(box[k] - 0.5 <= mid[k] <= box[k + 3] + 0.5 for k in range(3)):
        return False
    ka = _main_axis(ax)
    if ka is None:
        return "angled"
    k, s = ka
    face = box[k] if s > 0 else box[k + 3]          # the face of the box that looks at the stud's part
    d = s * (face - base[k])                        # > 0: gap before the box starts, < 0: box starts behind the base
    if not (-FACE_BEHIND <= d <= FACE_AHEAD):
        return False
    return tuple(s if j == k else 0 for j in range(3))


def _bottom(p):
    """World direction the part's underside faces (+y up), or None when unknown."""
    M = p.get("M")
    if M is None:
        return None
    v = (M[0][1], -M[1][1], M[2][1])
    n = sum(x * x for x in v) ** 0.5
    return tuple(round(x / n) for x in v) if n > 1e-6 else None


def connections(P, studlib):
    n = len(P)
    S = [studlib.world(p) for p in P]
    con = [dict() for _ in range(n)]
    reach = STUD_H + 1.0
    for i in range(n):
        A = P[i]["box"]
        for j in range(i):
            B = P[j]["box"]
            if max(B[0] - A[3], A[0] - B[3], B[1] - A[4], A[1] - B[4], B[2] - A[5], A[2] - B[5]) > reach:
                continue
            for carrier, other, studs, box in ((j, i, S[j], A), (i, j, S[i], B)):
                for base, ax in studs:
                    r = enters(base, ax, box)
                    if r is False:
                        continue
                    # a stud is received by the underside of a part: one that runs into a side wall or a top is
                    # not a connection (0.6% of stud entries in the selected models)
                    if r != "angled" and _bottom(P[other]) not in (None, tuple(-v for v in r)):
                        continue
                    if r == "angled":
                        con[i].setdefault(j, None)
                        con[j].setdefault(i, None)
                    else:
                        # the part receiving the stud comes from where the stud points; the carrier from the opposite
                        d_other = r
                        d_carrier = tuple(-v for v in r)
                        con[other][carrier] = d_other
                        con[carrier][other] = d_carrier
                    break
                else:
                    continue
                break
    return con


def _compare(P, con):
    t = dict(parts=0, box=0, stud=0, both=0, stud_only=0, box_only=0, none=0, sideways=0, angled=0,
             pair_both=0, pair_box_only=0, pair_stud_only=0)
    for i, p in enumerate(P):
        boxc = set(p["sup"] + p["hang"])
        studc = {j for j in con[i] if j < i}
        t["parts"] += 1
        t["box"] += bool(boxc)
        t["stud"] += bool(studc)
        t["both"] += bool(boxc and studc)
        t["stud_only"] += bool(studc and not boxc)
        t["box_only"] += bool(boxc and not studc)
        t["none"] += not boxc and not studc
        dirs = {con[i][j] for j in studc}
        t["sideways"] += any(d is not None and d[1] == 0 for d in dirs)
        t["angled"] += None in dirs
        t["pair_both"] += len(boxc & studc)
        t["pair_box_only"] += len(boxc - studc)
        t["pair_stud_only"] += len(studc - boxc)
    return t


if __name__ == "__main__":
    import csv
    import json
    import deps_omr as D
    lib = D.PartLibrary()
    sl = StudLibrary(lib)
    if sys.argv[1:] == ["--selected"]:
        tot = {}
        for r in csv.DictReader(open(os.path.join(D.DATA, "selected.csv"))):
            parts = D.Model(os.path.join(D.DATA, r["file"]), lib).linearize()
            D.analyse(parts, contact="box")
            P = [p for p in parts if p["box"] is not None]
            for k, v in _compare(P, connections(P, sl)).items():
                tot[k] = tot.get(k, 0) + v
        print(json.dumps(tot, indent=1))
    else:
        for mpd in sys.argv[1:]:
            parts = D.Model(mpd, lib).linearize()
            D.analyse(parts, contact="box")
            P = [p for p in parts if p["box"] is not None]
            con = connections(P, sl)
            for i, p in enumerate(P):
                e = {j: d for j, d in con[i].items() if j < i}
                print("%3d %-11s step%3d box=%-22s stud=%-22s from=%s" % (
                    i, p["stem"][:11], p["step"], sorted(p["sup"] + p["hang"]), sorted(e),
                    sorted({NAMES.get(d, "angled") for d in e.values()})))
            print(json.dumps(_compare(P, con)))
    lib.save()
