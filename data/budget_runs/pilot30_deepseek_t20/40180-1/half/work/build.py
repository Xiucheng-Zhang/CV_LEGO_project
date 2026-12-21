from brickagent import Assembly, Pose, ID, spin, UP

BASE_POSE = Pose((0, 0, 1, 0, 1, 0, -1, 0, 0), (-10.0, 0.0, -10.0))
Z90 = spin(UP, 90)


def build():
    m = Assembly("theater")
    base = m.add("3036", pose=BASE_POSE, color="black")

    def S(x, y, z, part=None):
        return (part or base).stud.near((x, y, z))

    def put(stem, color, x, y, z, part=None, by=("hole", 0), orient=ID, **kw):
        return m.attach(stem, to=S(x, y, z, part), by=by, color=color, orient=orient, **kw)

    def on(part, stem, color, by=("hole", 0), orient=None, **kw):
        kw2 = {} if orient is None else {"orient": orient}
        return m.attach(stem, to=part.stud[0], by=by, color=color, **kw2, **kw)

    # ---------------- plaza (front, z <= -30) ----------------
    put("3023b", "green", -60, 0, -80)
    put("3023b", "green", 20, 0, -80)
    put("2412b", "white", -20, 0, -80)
    put("3070b", "light bluish grey", -20, 0, -60)
    put("3070b", "light bluish grey", 0, 0, -60)
    put("3069b", "red", -20, 0, -40)
    put("3069b", "red", 20, 0, -40)
    pot1 = put("6141", "dark purple", -60, 0, -60, by=("tube", 0))
    put("33291", "bright green", 0, 0, 0, part=pot1, by=("tube", 0))
    pot2 = put("6141", "dark purple", 40, 0, -60, by=("tube", 0))
    put("33291", "bright green", 0, 0, 0, part=pot2, by=("tube", 0))

    # ---------------- walls ----------------
    c1 = {}
    c1[(-60, -20)] = put("3065", "trans clear", -60, 0, -20)
    c1[(-20, -20)] = put("3004", "medium blue", -20, 0, -20)
    c1[(20, -20)] = put("3065", "trans clear", 20, 0, -20)
    c1[(-60, 40)] = put("3065", "trans clear", -60, 0, 40)
    c1[(-20, 40)] = put("3065", "trans clear", -20, 0, 40)
    c1[(20, 40)] = put("3065", "trans clear", 20, 0, 40)
    c1[("L",)] = put("3004", "medium blue", -60, 0, 0, orient=Z90)
    c1[("R",)] = put("3004", "medium blue", 40, 0, 0, orient=Z90)

    c2 = {k: on(br, "98283", "dark tan") for k, br in c1.items()}

    # white band across the front
    b1 = m.attach("3710", to=c2[(-60, -20)].stud[0], by=("hole", 0), color="white")
    b2 = m.attach("3024", to=c2[(20, -20)].stud[0], by=("hole", 0), color="white")
    b3 = m.attach("3024", to=c2[(20, -20)].stud[1], by=("hole", 0), color="white")

    c3 = {}
    c3[(-60, -20)] = m.attach("98283", to=b1.stud[0], by=("hole", 0), color="dark tan")
    c3[(-20, -20)] = m.attach("98283", to=b1.stud[2], by=("hole", 0), color="dark tan")
    c3[(20, -20)] = m.attach("98283", to=b2.stud[0], by=("hole", 0), color="dark tan")
    c3[(-60, 40)] = on(c2[(-60, 40)], "3622", "dark bluish grey")
    c3[(20, 40)] = on(c2[(20, 40)], "3622", "dark bluish grey")
    c3[("L",)] = on(c2[("L",)], "32000", "dark bluish grey")
    c3[("R",)] = on(c2[("R",)], "32000", "dark bluish grey")

    # ---------------- roof ----------------
    m.attach("87079", to=c3[(-60, -20)].stud[1], by=("hole", 0), orient=Z90, color="dark blue")
    m.attach("87079", to=c3[(20, -20)].stud[1], by=("hole", 0), orient=Z90, color="dark blue")

    # ---------------- upper tier + tower ----------------
    t = m.attach("87087", to=c3[(-20, -20)].stud[1], by=("hole", 0), color="white")
    pl = on(t, "3023b", "light bluish grey")
    pl2 = on(pl, "3023b", "light bluish grey")
    curve = on(pl2, "6091", "white")
    on(curve, "3070b", "white")

    disc = m.attach("6141", to=c3[(-20, -20)].stud[0], by=("tube", 0), orient=ID, color="trans yellow")
    for _ in range(3):
        disc = m.attach("6141", to=disc.stud[0], by=("tube", 0), orient=ID, color="trans yellow")

    return m


if __name__ == "__main__":
    from brickagent import check, view, write, connections, parts
    model = build()
    print("parts:", len(parts(model)))
    print("components:", len(connections(model).components))
    check(model)
    write(model, "model.mpd")
    view(model, "render.png")
