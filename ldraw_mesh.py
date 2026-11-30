"""Triangle meshes of LDraw parts (flattened through sub-files and primitives), plus the LDConfig colour table.

tris_for(ref) -> list of (colour_code, (p0, p1, p2)) in the file's local LDraw coordinates. Colour 16 means
"inherit from the placing line"; quads are split into two triangles; mirrored sub-file matrices flip the winding so
normals stay consistent.  Only the files a model actually uses are parsed; results are cached in memory.
Usage (test):  python3 -I ldraw_mesh.py 3001.dat 3626b.dat
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ldraw_geom import PartLibrary, LIB, _mat, apply  # noqa: E402

LDCONFIG = os.path.join(LIB, "LDConfig.ldr")


def load_colours(path=LDCONFIG):
    """code -> {'name', 'rgb': (r,g,b) in 0..1 sRGB, 'alpha': 0..1}"""
    cols = {}
    if not os.path.exists(path):
        return cols
    for line in open(path, encoding="utf-8", errors="replace"):
        tok = line.split()
        if len(tok) < 6 or tok[0] != "0" or tok[1] != "!COLOUR":
            continue
        try:
            code = int(tok[tok.index("CODE") + 1])
            hexv = tok[tok.index("VALUE") + 1].lstrip("#")
            rgb = tuple(int(hexv[i:i + 2], 16) / 255 for i in (0, 2, 4))
            alpha = int(tok[tok.index("ALPHA") + 1]) / 255 if "ALPHA" in tok else 1.0
        except (ValueError, IndexError):
            continue
        cols[code] = {"name": tok[2], "rgb": rgb, "alpha": alpha}
    return cols


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


class MeshLibrary(PartLibrary):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.tris = {}

    def tris_for(self, ref, stack=frozenset()):
        key = ref.lower().replace("\\", "/").rsplit("/", 1)[-1]
        if key in self.tris:
            return self.tris[key]
        path = self.resolve(ref)
        if path is None or key in stack:
            self.missing.add(key)
            self.tris[key] = []
            return []
        out = tris_from_lines(open(path, encoding="utf-8", errors="replace"), self, stack | {key})
        self.tris[key] = out
        return out


def tris_from_lines(lines, lib, stack, block_lookup=None):
    """Parse LDraw lines into local-space triangles. block_lookup(ref) may return a list of raw lines (MPD blocks)."""
    out = []
    invert_next = False
    for raw in lines:
        tok = raw.split() if isinstance(raw, str) else raw
        if not tok:
            continue
        if tok[0] == "0":
            if len(tok) >= 3 and tok[1] == "BFC" and "INVERTNEXT" in tok:
                invert_next = True
            continue
        if tok[0] == "1" and len(tok) >= 15:
            ref = " ".join(tok[14:])
            try:
                colour = int(tok[1])
            except ValueError:
                colour = 16
            M, t = _mat(tok)
            sub = None
            if block_lookup is not None:
                sub = block_lookup(ref, stack)
            if sub is None:
                sub = lib.tris_for(ref, stack)
            flip = det3(M) < 0
            for c, (p0, p1, p2) in sub:
                cc = colour if c == 16 else c
                q0, q1, q2 = apply(M, t, p0), apply(M, t, p1), apply(M, t, p2)
                out.append((cc, (q0, q2, q1) if flip else (q0, q1, q2)))
            invert_next = False
        elif tok[0] in ("3", "4") and len(tok) >= (11 if tok[0] == "3" else 14):
            try:
                colour = int(tok[1])
                n = 3 if tok[0] == "3" else 4
                pts = [tuple(map(float, tok[2 + 3 * k: 5 + 3 * k])) for k in range(n)]
            except ValueError:
                continue
            if colour == 24:
                colour = 16
            out.append((colour, (pts[0], pts[1], pts[2])))
            if n == 4:
                out.append((colour, (pts[0], pts[2], pts[3])))
    return out


if __name__ == "__main__":
    lib = MeshLibrary()
    cols = load_colours()
    print(len(cols), "colours; code 4 =", cols.get(4))
    for ref in sys.argv[1:] or ["3005.dat", "3001.dat", "3626b.dat", "2780.dat"]:
        tris = lib.tris_for(ref)
        own = sum(1 for c, _ in tris if c != 16)
        print("%-10s %6d triangles, %d with their own colour" % (ref, len(tris), own))
    if lib.missing:
        print("missing:", sorted(lib.missing)[:10])
