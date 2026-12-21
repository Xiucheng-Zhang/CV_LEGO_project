from brickagent import Assembly, move, check, view, connections


TAN = "tan"
LG = "light bluish grey"
DG = "dark bluish grey"
BK = "black"
GN = "dark green"
WH = "white"


def build():
    m = Assembly("bigben")

    # ---- platform: one 6x10 plate (200 x 120 LDU) ----
    slab = m.add("3033", pose=move(0, -8, 0), color=BK)

    def tops(o):
        for grp in ("stud", "open"):
            g = getattr(o, grp)
            try:
                g[0]
                return g
            except Exception:
                pass
        raise RuntimeError("no top connector")

    def seat(stem, color, target, x, y, z, yaw=None, hole=0, align=None):
        c = tops(target).near((x, y, z))
        kw = {}
        if yaw is not None:
            kw["yaw"] = yaw
        if align is not None:
            kw["align"] = align
        for by in (("hole", hole), ("tube", 0), None):
            try:
                if by is None:
                    return m.attach(stem, to=c, color=color, **kw)
                return m.attach(stem, to=c, by=by, color=color, **kw)
            except Exception:
                pass
        raise RuntimeError("cannot seat " + stem)

    # ---- base surface ----
    seat("4162p0g", BK, slab, -70, -8, -50)
    seat("4162", BK, slab, -70, -8, 50)
    for z in (-30, -10, 10, 30):
        seat("3794b", LG, slab, -90, -8, z)
        seat("3794b", LG, slab, 70, -8, z)

    # ---- building: 6x4 ring, 2 brick levels ----
    XS = [-50, -30, -10, 10, 30, 50]
    ZS = [-30, -10, 10, 30]
    ring = [(x, z) for x in XS for z in ZS if abs(x) == 50 or abs(z) == 30]
    tower = [(10, -30), (50, -30), (10, 10), (50, 10)]
    tset = set(tower)
    ring_u = [p for p in ring if p not in tset]

    top = {}
    for k in (0, 1):
        for (x, z) in ring_u:
            stem = "3062b" if abs(x) == 50 else "3005"
            prev = slab if k == 0 else top[(x, z)]
            top[(x, z)] = seat(stem, TAN, prev, x, -8 - 24 * k, z)
    turrets = [(-50, -30), (-50, 30), (50, 30)]
    for (x, z) in ring_u:
        if (x, z) not in turrets:
            seat("3070b", TAN, top[(x, z)], x, -80, z)
    for (x, z) in turrets:
        t = seat("3062b", TAN, top[(x, z)], x, -80, z)
        seat("3024", DG, t, x, -104, z)

    # ---- tower: 3x3, 8 rib levels ----
    ttop = {}
    for (x, z) in tower:
        ttop[(x, z)] = seat("3062b", TAN, slab, x, -8, z)
    ctr = seat("3005", TAN, slab, 30, -8, -10)
    for k in range(1, 8):
        for (x, z) in tower:
            ttop[(x, z)] = seat("3062b", TAN, ttop[(x, z)], x, -8 - 24 * k, z)
        ctr = seat("3005", TAN, ctr, 30, -8 - 24 * k, -10)

    # ---- clock base: plates bridging a corner to each edge midpoint ----
    edges = [(30, -30), (30, 10), (10, -10), (50, -10)]
    near_corner = {(30, -30): (10, -30), (30, 10): (50, 10),
                   (10, -10): (10, 10), (50, -10): (50, -30)}
    plate_dir = {(30, -30): (1, 0, 0), (30, 10): (-1, 0, 0),
                 (10, -10): (0, 0, -1), (50, -10): (0, 0, 1)}
    edge_plate = {}
    for e in edges:
        c = near_corner[e]
        edge_plate[e] = seat("3023b", TAN, ttop[c], c[0], -176, c[1],
                             align=((1, 0, 0), plate_dir[e]))

    # ---- clock bricks + faces ----
    face_dir = {(30, -30): (0, 0, -1), (30, 10): (0, 0, 1),
                (10, -10): (-1, 0, 0), (50, -10): (1, 0, 0)}
    clocks = {}
    for e in edges:
        h = seat("87087", WH, edge_plate[e], e[0], -184, e[1],
                 align=((0, 0, -1), face_dir[e]))
        m.attach("4150p03", to=h.open[0], by=("hole", 3), color=WH)
        clocks[e] = h

    # ---- dark grey band above the clock faces ----
    for e in edges:
        seat("3070b", DG, clocks[e], e[0], -200, e[1])

    # ---- narrow top of tower, then spire ----
    c1 = seat("3005", TAN, ctr, 30, -200, -10)
    c2 = seat("3005", TAN, c1, 30, -224, -10)
    c3 = seat("3005", TAN, c2, 30, -248, -10)
    sp = m.attach("3688", to=tops(c3)[0], by=("tube", 0), color=DG)
    m.attach("59900", to=sp.open[0], color=DG)

    return m


if __name__ == "__main__":
    m = build()
    print(check(m))
    print("components", len(connections(m).components))
    view(m, "render.png")
