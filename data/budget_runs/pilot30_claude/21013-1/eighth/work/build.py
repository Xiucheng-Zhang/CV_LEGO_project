from brickagent import Assembly, ID, UP, at, spin, check, connections

TAN = "tan"
R90 = spin(UP, 90)


def _conns(part, kinds):
    out = []
    for k in kinds:
        try:
            out += [(k, i, c) for i, c in enumerate(getattr(part, k))]
        except Exception:
            pass
    return out


def put(m, stem, cx, cz, supports, rot=ID, color=TAN):
    """Attach `stem` with its origin at (cx, cz) onto studs of any support part."""
    if not isinstance(supports, (list, tuple)):
        supports = [supports]
    scratch = Assembly("s")
    p = scratch.add(stem, pose=rot)
    for kind, i, h in _conns(p, ("hole", "tube")):
        tx, tz = cx + h.at[0], cz + h.at[2]
        for sup in supports:
            for sk, si, s in _conns(sup, ("stud", "open")):
                if abs(s.at[0] - tx) < 0.5 and abs(s.at[2] - tz) < 0.5:
                    return m.attach(stem, to=s, by=(kind, i), orient=rot, color=color)
    raise ValueError(f"no seat for {stem} at {cx},{cz}")


def build():
    m = Assembly("big_ben")
    left = m.add("3033", pose=at(x=-3) @ R90, color="black")
    right = m.add("3033", pose=at(x=3) @ R90, color="black")
    base = [left, right]

    # ---------- tower: 1x1 column at (TX,TZ) with collars ----------
    TX, TZ = 50, -30
    below = right
    for unit in range(3):
        for k in range(4):
            below = put(m, "3062b", TX, TZ, below)
        if unit < 2:
            below = put(m, "3021", TX - 10, TZ, below, rot=R90)
    # top collar 3x3, clock level
    c1 = put(m, "3021", TX, TZ + 10, below)
    clk = []
    for dx, dz, ang in ((0, 20, 180), (20, 0, 90), (-20, 0, 270)):
        clk.append(put(m, "87087", TX + dx, TZ + dz, c1, rot=spin(UP, ang), color="white"))
    c2 = put(m, "3021", TX, TZ - 10, clk)
    clk.append(m.attach("87087", to=c2.hole.near((TX, -999, TZ - 20)), by=("stud", 0), orient=ID, color="white"))
    for b in clk:
        m.attach("4150p03", to=b.open[0], by=("hole", 1), color="white")
    sp = put(m, "3688", TX - 10, TZ - 10, c2, color="dark bluish grey")
    m.attach("59900", to=sp.open[0], by=("tube", 0), color="dark bluish grey")

    # ---------- annex (Westminster palace wing) ----------
    l1 = []
    for z in (30, 70):
        l1.append(put(m, "3622", -30, z, base))
        l1.append(put(m, "3005", 10, z, base))
        l1.append(put(m, "3622", 50, z, base))
    l2 = []
    for x in (-40, 0, 40):
        l2.append(put(m, "3021", x, 50, l1, rot=R90))
    l2.append(put(m, "3623", 70, 50, l1, rot=R90))
    for x in (-40, 0, 40):
        put(m, "3044b", x, 50, l2, rot=R90, color="dark bluish grey")
    for x, z in ((70, 70), (-50, 70), (70, 30)):
        put(m, "59900", x, z, l2)
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    from brickagent import view
    view(m, "preview.png")
