from brickagent import Assembly, UP, ID, at, spin, check, view, connectors


def _hole_idx(stem, tx, tz):
    best = None
    for i, c in enumerate(connectors(stem, "hole")):
        d = (c.at[0] - tx) ** 2 + (c.at[2] - tz) ** 2
        if best is None or d < best[0]:
            best = (d, i)
    return best[1]


TAN, SG, LBG, BK, DG = "tan", "sand green", "light bluish grey", "black", "dark bluish grey"


def build():
    m = Assembly("brandenburg_gate")

    # ---------------- dark base plate: 24 x 8 studs ----------------
    for z in (-3, -1, 1, 3):
        for x in (-6, 6):
            m.add("2445", pose=at(x=x, z=z), color=BK)

    # ---------------- grey plaza (rotated plates, 6/4 x 10) ----------------
    plaza = [m.add("3033", pose=at(x=x, y=-1) @ spin(UP, 90), color=DG) for x in (-6, 0, 6)]
    plaza += [m.add("3030", pose=at(x=x, y=-1) @ spin(UP, 90), color=DG) for x in (-11, 11)]

    def stud(x, z):
        best = None
        for p in plaza:
            for c in p.stud:
                d = (c.at[0] - x) ** 2 + (c.at[2] - z) ** 2
                if best is None or d < best[0]:
                    best = (d, c)
        return best[1]

    def column(x, z, n, col=TAN):
        c = m.attach("3062b", to=stud(x, z), by=("tube", 0), color=col)
        for _ in range(n - 1):
            c = m.attach("3062b", to=c.open[0], by=("tube", 0), color=col)
        return c

    # ---------------- central gate: 6 tall columns, 2-plate roof ----------------
    GZ = 10
    gcols = [column(x, GZ, 4) for x in (-110, -70, -30, 30, 70, 110)]
    ihL = _hole_idx("3795", -50, 10)   # plate centred -60, holes land on the columns
    ihR = _hole_idx("3795", 50, 10)
    roofL = m.attach("3795", to=gcols[0].open[0], by=("hole", ihL), color=TAN)
    roofR = m.attach("3795", to=gcols[5].open[0], by=("hole", ihR), color=TAN)

    # green band along the gate roof
    for plate, xs in ((roofL, (-110, -90, -70, -50, -30, -10)),
                      (roofR, (10, 30, 50, 70, 90, 110))):
        for x in xs:
            m.attach("54200", to=plate.stud.near((x, 0, GZ)), by=("hole", 0),
                     orient=ID, color=SG)

    # ---------------- quadriga on the gate roof ----------------
    horses = []
    for x in (-40, -20, 20, 40):
        plate = roofL if x < 0 else roofR
        horses.append(m.attach("4599a", to=plate.stud.near((x, 0, GZ)), by=("tube", 0),
                               orient=ID, color=LBG))
    body = m.attach("4623", to=horses[1].stud[0], by=("hole", 0), orient=ID, color=LBG)
    m.attach("4733", to=body.stud[0], by=("hole", 0), orient=ID, color=LBG)

    # ---------------- side wings: low colonnades with wide green roofs ----------------
    for s in (-1, 1):
        wc = [column(s * 150, GZ, 2), column(s * 170, GZ, 2)]
        wr = m.attach("3795", to=wc[1].open[0], by=("tube", 3 if s > 0 else 1),
                      color=TAN)
        for dz in (-10, 10):
            for x in (s * 150, s * 170, s * 190, s * 210):
                m.attach("54200", to=wr.stud.near((x, 0, GZ + dz)), by=("hole", 0),
                         orient=ID, color=SG)
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    from brickagent import parts
    print("parts:", len(parts(m)))
