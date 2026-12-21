from brickagent import Assembly, at, ID, UP, spin, check, connections

def build():
    m = Assembly("theater")
    base = m.add("3036", color="black")          # 6x8 ground plate, top face at y=0

    def on_base(part, x, z, color, orient=None):
        return m.attach(part, to=base.stud.near((x, 0, z)), by=("hole", 0),
                        color=color, orient=orient)

    def stack(first, part, color, orient=None, n=1):
        col = first
        for _ in range(n):
            col = m.attach(part, to=col.stud[0], by=("hole", 0), color=color, orient=orient)
        return col

    # ---- front ground details ----
    gl = on_base("3023b", -70, -50, "green")
    gr = on_base("3023b", 70, -50, "green")
    on_base("2412b", 0, -50, "white")
    on_base("3069b", -20, -30, "red")
    on_base("3069b", 20, -30, "red")

    # ---- plants on the green plates ----
    for g in (gl, gr):
        stem = m.attach("33291", to=g.stud[0], by=("tube", 0), color="bright green")
        m.attach("6141", to=stem.open[0], by=("tube", 0), color="dark purple")

    # ---- back wall (dark tan) ----
    tops = []
    for x in (-20, 20):
        col = on_base("98283", x, 50, "dark tan")
        col = stack(col, "3023b", "dark tan", n=2)
        tops.append(col)
    # ---- side walls (dark tan) ----
    for x in (-50, 50):
        for z in (-20, 20):
            col = on_base("98283", x, z, "dark tan", orient=spin(UP, 90))
            col = stack(col, "3023b", "dark tan", orient=spin(UP, 90), n=2)
            tops.append(col)

    # ---- roof: dark blue plate ----
    m.attach("3666", to=tops[1].stud[0], by=("hole", 0), color="dark blue")
    m.attach("3710", to=tops[2].stud[0], by=("hole", 0), color="dark blue")

    # ---- central tower rising from the floor ----
    tower = on_base("3004", 0, -10, "medium blue")
    tower = stack(tower, "3004", "medium blue", n=1)
    tower = stack(tower, "3024", "white", n=2)
    disc = tower
    for _ in range(4):
        disc = m.attach("6141", to=disc.stud[0], by=("tube", 0), color="trans yellow")
    return m

if __name__ == "__main__":
    m = build()
    check(m)
