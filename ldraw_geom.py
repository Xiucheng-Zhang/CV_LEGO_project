"""Axis-aligned bounding boxes of LDraw parts, in part-local LDraw units (LDU; 20 LDU = 1 stud, 24 = brick height).

Two boxes per part:
  body  -> geometry without stud primitives (stud*.dat / stug*.dat): the brick's solid envelope
  full  -> everything, studs included
Studs interpenetrate the part above, so contacts and blocking are judged on body boxes.
Boxes are cached in data/part_boxes.json.  Stdlib only.
Usage:  python3 -I ldraw_geom.py 3005.dat 3001.dat 2780.dat     (prints boxes)
"""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(ROOT, "data", "ldraw", "ldraw")
CACHE = os.path.join(ROOT, "data", "part_boxes.json")
SEARCH = ["parts", "p", os.path.join("parts", "s"), os.path.join("p", "48"), os.path.join("p", "8"), "models"]


def _mat(tok):
    """type-1 line tokens -> (3x3 rows, translation)."""
    x, y, z = map(float, tok[2:5])
    a, b, c, d, e, f, g, h, i = map(float, tok[5:14])
    return ((a, b, c), (d, e, f), (g, h, i)), (x, y, z)


def apply(M, t, p):
    return tuple(M[r][0] * p[0] + M[r][1] * p[1] + M[r][2] * p[2] + t[r] for r in range(3))


def compose(M1, t1, M2, t2):
    """(M1,t1) o (M2,t2): first apply child (M2,t2) then parent (M1,t1)."""
    M = tuple(tuple(sum(M1[r][k] * M2[k][c] for k in range(3)) for c in range(3)) for r in range(3))
    return M, apply(M1, t1, t2)


def box_of_points(pts):
    xs, ys, zs = zip(*pts)
    return [min(xs), min(ys), min(zs), max(xs), max(ys), max(zs)]


def transform_box(box, M, t):
    if box is None:
        return None
    corners = [(box[i], box[j], box[k]) for i in (0, 3) for j in (1, 4) for k in (2, 5)]
    return box_of_points([apply(M, t, c) for c in corners])


def merge(a, b):
    if a is None:
        return b
    if b is None:
        return a
    return [min(a[0], b[0]), min(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3]), max(a[4], b[4]), max(a[5], b[5])]


class PartLibrary:
    def __init__(self, lib=LIB, cache=CACHE):
        self.lib, self.cache_path = lib, cache
        self.index = {}
        for sub in SEARCH:
            d = os.path.join(lib, sub)
            if os.path.isdir(d):
                for fn in os.listdir(d):
                    if fn.lower().endswith(".dat"):
                        self.index.setdefault(fn.lower(), os.path.join(d, fn))
        self.boxes = {}
        if os.path.exists(cache):
            self.boxes = json.load(open(cache))
        self.dirty = 0
        self.missing = set()

    def resolve(self, ref):
        ref = ref.lower().replace("\\", "/")
        base = ref.rsplit("/", 1)[-1]
        if base in self.index:
            return self.index[base]
        # explicit sub-directory references like s/xxx.dat or 48/xxx.dat
        cand = os.path.join(self.lib, "parts", ref.replace("/", os.sep))
        if os.path.exists(cand):
            return cand
        cand = os.path.join(self.lib, "p", ref.replace("/", os.sep))
        if os.path.exists(cand):
            return cand
        return None

    def canonical(self, ref, depth=0):
        """File name of the part a reference really is: LDraw keeps renamed parts as stubs whose header reads
        "~Moved to <new name>".  Returns the lower-case base name, e.g. 3023.dat -> 3023b.dat."""
        base = ref.lower().replace("\\", "/").rsplit("/", 1)[-1]
        cache = self.__dict__.setdefault("_canon", {})
        if base not in cache:
            out, path = base, self.resolve(ref)
            if path is not None and depth < 4:
                head = open(path, encoding="utf-8", errors="replace").readline().split()
                if len(head) >= 4 and head[1] == "~Moved" and head[2].lower() == "to":
                    target = head[3].lower() + ".dat"
                    if self.resolve(target) is not None:
                        out = self.canonical(target, depth + 1)
            cache[base] = out
        return cache[base]

    @staticmethod
    def is_stud(ref):
        base = ref.lower().replace("\\", "/").rsplit("/", 1)[-1]
        return base.startswith("stud") or base.startswith("stug")

    def _compute(self, path, stack):
        body, full = None, None
        for raw in open(path, encoding="utf-8", errors="replace"):
            tok = raw.split()
            if not tok:
                continue
            if tok[0] == "1" and len(tok) >= 15:
                ref = " ".join(tok[14:])
                M, t = _mat(tok)
                sb, sf = self.boxes_for(ref, stack)
                full = merge(full, transform_box(sf, M, t))
                if not self.is_stud(ref):
                    body = merge(body, transform_box(sb, M, t))
            elif tok[0] in ("2", "3", "4", "5"):
                n = {"2": 2, "3": 3, "4": 4, "5": 4}[tok[0]]
                try:
                    pts = [tuple(map(float, tok[2 + 3 * k: 5 + 3 * k])) for k in range(n)]
                except ValueError:
                    continue
                if tok[0] == "5":
                    pts = pts[:2]  # conditional line: only the two real endpoints
                b = box_of_points(pts)
                body, full = merge(body, b), merge(full, b)
        return body, full

    def boxes_for(self, ref, stack=frozenset()):
        """(body_box, full_box) in the referenced file's local coordinates; None if the file is unknown/empty."""
        key = ref.lower().replace("\\", "/").rsplit("/", 1)[-1]
        if key in self.boxes:
            b = self.boxes[key]
            return b["body"], b["full"]
        path = self.resolve(ref)
        if path is None or key in stack:
            self.missing.add(key)
            return None, None
        body, full = self._compute(path, stack | {key})
        self.boxes[key] = {"body": body, "full": full}
        self.dirty += 1
        if self.dirty % 500 == 0:
            self.save()
        return body, full

    def save(self):
        json.dump(self.boxes, open(self.cache_path, "w"))


if __name__ == "__main__":
    lib = PartLibrary()
    for ref in sys.argv[1:] or ["3005.dat", "3001.dat", "3024.dat", "3794.dat", "2780.dat", "3626b.dat", "3700.dat"]:
        body, full = lib.boxes_for(ref)
        print("%-12s body=%s  full=%s" % (ref, [round(v, 1) for v in body] if body else None, [round(v, 1) for v in full] if full else None))
    lib.save()
    if lib.missing:
        print("missing:", sorted(lib.missing)[:20])
