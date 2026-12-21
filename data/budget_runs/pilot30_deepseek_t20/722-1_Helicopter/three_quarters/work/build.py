from brickagent import Assembly, at


def build():
    m = Assembly("helicopter")
    floor = m.add("3036", color="red")            # belly plate 8(x) x 6(z)

    def FS(ix, iz):
        return floor.stud[6 * ix + iz]

    # ---------------- landing skids ----------------
    struts = {}
    for sx in (-30.0, 30.0):
        for sz in (-30.0, 30.0):
            struts[(sx, sz)] = m.attach("3005", to=floor.hole.near((sx, 8, sz)),
                                        by=("stud", 0), color="red")
    for sz in (-30.0, 30.0):
        m.attach("3666", to=struts[(-30.0, sz)].hole[0], by=("stud", 1), color="red")

    # ---------------- fuselage side walls (two bricks tall) ----------------
    tops = {}
    for iz in (0, 5):
        low = m.attach("3008", to=FS(0, iz), by=("hole", 0), color="red")
        tops[iz] = m.attach("3008", to=low.stud[0], by=("hole", 0), color="red")

    # ---------------- roof plates, centre left open for the pylon ----------------
    m.attach("3020", to=tops[0].stud[3], by=("hole", 2), color="red")
    m.attach("3020", to=tops[5].stud[3], by=("hole", 3), color="red")

    # ---------------- tail bulkhead + boom ----------------
    bulk = m.attach("3003", to=FS(6, 2), by=("hole", 0), color="red")
    boom1 = m.attach("3795", to=bulk.stud[0], by=("hole", 0), color="red")
    boom2 = m.attach("3795", to=boom1.stud[10], by=("hole", 0), color="red")

    # ---------------- tail fin + tail rotor ----------------
    fin = m.attach("3004", to=boom2.stud[10], by=("hole", 0), color="red")
    ftop = m.attach("3021", to=fin.stud[0], by=("hole", 0), color="red")
    fplate = m.attach("3024", to=ftop.stud[2], by=("hole", 0), color="trans yellow")
    m.attach("3461", to=fplate.stud[0], by=("hole", 0), color="yellow")

    # ---------------- nose + canopy ----------------
    m.attach("3678a", to=FS(0, 1), by=("hole", 0), color="trans clear")
    m.attach("3678a", to=FS(0, 3), by=("hole", 0), color="trans clear")

    # ---------------- pylon + main rotor ----------------
    b1 = m.attach("3004", to=FS(3, 2), by=("hole", 0), color="red")
    b2 = m.attach("3004", to=b1.stud[0], by=("hole", 0), color="red")
    b3 = m.attach("3004", to=b2.stud[0], by=("hole", 0), color="red")
    r1 = m.attach("3024", to=b3.stud[0], by=("hole", 0), color="light grey")
    r2 = m.attach("3024", to=r1.stud[0], by=("hole", 0), color="light grey")
    prop = m.attach("3461", to=r2.stud[0], by=("hole", 0), color="yellow")

    bladeA = m.attach("3460", to=prop.stud[5], by=("hole", 7),
                      align=((1, 0, 0), (0, 0, 1)), color="red")
    bladeB = m.attach("3460", to=prop.stud[2], by=("hole", 0),
                      align=((1, 0, 0), (0, 0, 1)), color="red")
    m.attach("3023b", to=bladeA.stud[0], by=("hole", 1), color="light grey")
    m.attach("3023b", to=bladeB.stud[7], by=("hole", 0), color="light grey")
    return m


if __name__ == "__main__":
    import brickagent as b

    model = build()
    b.check(model)
    b.write(model, "model.mpd")
