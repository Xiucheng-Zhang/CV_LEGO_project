from brickagent import Assembly, UP, at, check, spin, view, parts, connections, measure


def build():
    unit = Assembly("townhall")
    m = unit

    def XY(col, row):
        return (-70 + 20 * col, -50 + 20 * row)

    base = m.add("3036", color="black")

    def on(parent, part, col, row, ytop, col_name, **kw):
        x, z = XY(col, row)
        return m.attach(part, to=parent.stud.near((x, ytop, z)),
                        by=("hole", 0), color=col_name, **kw)

    def on_rot(parent, part, col, row, ytop, col_name, **kw):
        return on(parent, part, col + 1, row, ytop, col_name,
                  orient=spin(UP, 90), **kw)

    def bstud(col, row, y=0.0):
        x, z = XY(col, row)
        return base.stud.near((x, y, z))

    # ---------- ground floor: 4 wide x 3 deep, tan walls, glazed front ----------
    s1 = on(base, "3003", 2, 0, 0, "tan")            # cols2-3 rows0-1
    s2 = on(base, "3003", 4, 0, 0, "tan")            # cols4-5 rows0-1
    on(base, "3065", 2, 2, 0, "trans clear")         # glazing cols2-3 row2
    on(base, "3065", 4, 2, 0, "trans clear")         # glazing cols4-5 row2

    # ---------- white trim band (turned 2x3 plates) ----------
    w1 = on_rot(s1, "3021", 2, 0, -24, "white")      # cols2-3 rows0-2
    w2 = on_rot(s2, "3021", 4, 0, -24, "white")      # cols4-5 rows0-2

    # ---------- upper storey floor ----------
    c1 = on_rot(w1, "3021", 2, 0, -32, "tan")
    c2 = on_rot(w2, "3021", 4, 0, -32, "tan")

    # ---------- green roof slopes around the tower ----------
    ring = {c1: [(2, 0), (2, 1), (2, 2), (3, 2)],
            c2: [(5, 0), (5, 1), (5, 2), (4, 2)]}
    for parent, cells in ring.items():
        for (col, row) in cells:
            on(parent, "54200", col, row, -40, "sand green")

    # ---------- tower (2x2 at cols 3-4, rows 0-1) ----------
    ta0 = on(c1, "3005", 3, 0, -40, "tan")
    ta1 = on(c1, "3005", 3, 1, -40, "tan")
    ta2 = on(c2, "3005", 4, 0, -40, "tan")
    ta3 = on(c2, "3005", 4, 1, -40, "tan")
    tb0 = on(ta0, "3005", 3, 0, -64, "tan")
    on(ta2, "3005", 4, 0, -64, "tan")
    t11 = on(ta1, "11211", 4, 1, -64, "tan", orient=spin(UP, 180))

    # clock tile mounted vertically on the tower's front side studs
    clock = m.attach("4150p03", to=t11.open[0], by=("hole", 0), color="white")

    cap = on(tb0, "3022", 3, 0, -88, "tan")
    x3, z0 = XY(3, 0)
    m.attach("30367b", to=cap.stud.near((x3, -96, z0)), by=("hole", 0),
             color="light bluish grey")

    # ---------- paved forecourt / lawn ----------
    on(base, "3666", 0, 3, 0, "light bluish grey")   # cols0-5 row3
    on(base, "3023b", 6, 3, 0, "green")              # cols6-7 row3
    g4 = on(base, "3710", 2, 4, 0, "light bluish grey")   # cols2-5 row4
    on_rot(base, "3021", 0, 0, 0, "white")                # cols0-1 rows0-2
    on_rot(base, "3021", 6, 0, 0, "white")                # cols6-7 rows0-2
    on(base, "3710", 2, 5, 0, "light bluish grey")        # cols2-5 row5
    m.attach("33291", to=bstud(7, 5), by=("tube", 0), color="bright green")
    fl = m.attach("33291", to=bstud(0, 5), by=("tube", 0), color="bright green")
    m.attach("6141", to=fl.open[0], by=("tube", 0), color="red")

    # ---------- street furniture ----------
    m.attach("64644", to=bstud(7, 4), by=("tube", 0), color="black")
    x4f, z4f = XY(4, 4)
    m.attach("33320", to=g4.stud.near((x4f, 0, z4f)), by=("hole", 0),
             color="dark bluish grey")

    scene = Assembly("model")
    scene.add(unit, pose=spin(UP, 180))
    return scene


if __name__ == "__main__":
    model = build()
    print(len(parts(model)), "pieces")
    print("components:", len(connections(model).components))
    check(model)
    model.write("model.mpd")
    view(model, "render.png")
    print("ok")
