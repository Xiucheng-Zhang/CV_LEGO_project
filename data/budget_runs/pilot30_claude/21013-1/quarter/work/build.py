from brickagent import Assembly, UP, ID, at, move, spin, check

TAN = "tan"
SHAFT = 10
WING = 4
R90 = spin(UP, 90)


def build():
    m = Assembly("big_ben")
    # base
    m.add("3033", pose=move(60, -8, 0) @ R90, color="black")
    m.add("3033", pose=move(-60, -8, 0) @ R90, color="black")
    for x in (-20, -60):
        m.add("3021", pose=move(x, -16, -30) @ R90, color="dark green")

    # tower: corner columns
    corners = [(10, -50), (50, -50), (10, -10), (50, -10)]
    y = -8
    for i in range(SHAFT):
        for (x, z) in corners:
            m.add("3062b", pose=move(x, y - 24, z), color=TAN)
        y -= 24
    # band below clock
    def band(y):
        p = m.add("3021", pose=move(20, y - 8, -30) @ R90, color=TAN)
        m.add("3623", pose=move(50, y - 8, -30) @ R90, color=TAN)
        return y - 8, p
    y, _ = band(y)
    # clock layer
    for (x, z) in corners:
        m.add("3005", pose=move(x, y - 24, z), color=TAN)
    # 87087 stud faces -z natively
    faces = [((30, -50), 0, (0, 0, -1)), ((50, -30), 90, (1, 0, 0)),
             ((30, -10), 180, (0, 0, 1)), ((10, -30), -90, (-1, 0, 0))]
    for (x, z), ang, out in faces:
        b = m.add("87087", pose=move(x, y - 24, z) @ spin(UP, ang), color="white")
        m.attach("4150p03", to=b.open[0], by=("hole", 3), align=((0, 0, 1), (0, -1, 0)), color="white")
    y -= 24
    y, bandtop = band(y)
    jump = m.attach("6141", to=bandtop.stud.near((30, y, -30)), by=("tube", 0), color=TAN)
    top = m.attach("3022", to=jump.stud[0], by=("tube", 0), orient=ID, color=TAN)
    y -= 8
    y -= 8
    roof = m.attach("3688", to=top.stud[0], by=("hole", 0), orient=ID, color="dark bluish grey")
    m.attach("59900", to=roof.stud[0] if False else roof.open[0], by=("tube", 0), color="dark bluish grey")

    # wing x -70..70, z 0..60
    cols = [(-70, 50), (-30, 50), (10, 50), (50, 50)]
    y = -8
    for i in range(WING):
        for (x, z) in cols:
            m.add("3005", pose=move(x, y - 24, z), color=TAN)
        y -= 24
    slab = {}
    for x in (-60, -20, 20):
        slab[x] = m.add("3021", pose=move(x, y - 8, 30) @ R90, color=TAN)
    m.attach("3623", to=slab[-20].stud.near((-10, y - 8, 50)), by=("hole", 0), orient=ID, color=TAN)
    for z in (10, 50):
        m.attach("59900", to=slab[-60].stud.near((-70, y - 8, z)), by=("tube", 0), color=TAN)
    m.add("3623", pose=move(50, y - 8, 30) @ R90, color=TAN)
    return m


if __name__ == "__main__":
    from brickagent import connections
    model = build()
    cs = connections(model).components
    print(len(cs), [len(c) for c in cs])
    check(model)
