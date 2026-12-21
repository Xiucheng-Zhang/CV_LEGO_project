from brickagent import Assembly, at, spin, UP, check

G = "green"; W = "white"; LB = "light bluish grey"; Y = "yellow"
K = "black"; DB = "dark bluish grey"; RB = "reddish brown"; TO = "trans orange"


def build():
    m = Assembly("speeder")
    add = lambda stem, x, y, z, c: m.add(stem, pose=at(x=x, y=y, z=z), color=c)

    # ---------------- chassis floor (top at y=0), z -5..5 studs ----------------
    add("3035", 0, 0, -3, LB)
    add("3036", 0, 0, 2, LB)

    # ---- L1 : 8 wide, bridges the floor seam ----
    for z in (-4, -1, 1, 3):
        add("3034", 0, -1, z, G)
    add("3460", 0, -1, -2.5, LB)
    add("3460", 0, -1, 4.5, LB)

    # ---- L2 : 6 wide body base ----
    add("3032", 0, -2, -3, G)
    add("3032", 0, -2, 1, LB)
    add("3795", 0, -2, 4, DB)

    # ---- L3 : 8 wide green hull ----
    add("3460", 0, -3, -4.5, G)
    add("3460", 0, -3, -3.5, G)
    add("3034", 0, -3, -2, G)
    add("3034", 0, -3, 0, G)
    add("3020", 0, -3, 2, G)
    add("3020", 0, -3, 4, G)

    # ---- L4 : upper green hull ----
    add("4162", 0, -4, -4.5, G)
    add("3460", 0, -4, -3.5, G)
    add("3666", 0, -4, -2.5, G)
    add("3666", 0, -4, -1.5, G)
    add("3710", 0, -4, -0.5, G)
    add("3710", 0, -4, 0.5, G)
    add("3710", 0, -4, 1.5, G)
    add("3710", 0, -4, 2.5, G)
    add("3023b", 0, -4, 3.5, G)
    add("3023b", 0, -4, 4.5, G)

    # ---- L5 : nose plate, hood, rear deck ----
    add("3069b", 0, -5, -4.5, Y)     # yellow nose plate
    add("2431", 0, -5, -3.5, W)      # white hood
    add("3022", 0, -5, -2, W)
    add("3022", 0, -5, 0, W)
    add("3020", 0, -5, 2, K)
    add("3020", 0, -5, 4, K)

    # ---- L6 : cockpit pillars, rear plate, spoiler posts ----
    add("3069b", 0, -6, 2.5, Y)      # yellow rear plate
    cols = [G, G, G, G, LB, LB, RB, RB]
    i = 0
    for x in (-0.5, 0.5):
        for z in (-2.5, -1.5, -0.5, 0.5):
            add("3024", x, -6, z, cols[i]); i += 1
    for x in (-0.5, 0.5):
        for z in (3.5, 4.5):
            add("3024", x, -6, z, G)

    # ---- L7 : white roof, spoiler wing ----
    for z in (-2.5, -1.5, -0.5, 0.5):
        add("3069b", 0, -7, z, W)
    add("3023b", 0, -7, 3.5, G)
    add("3023b", 0, -7, 4.5, G)

    # ---- lights ----
    for x in (-1.5, 1.5):
        add("6141", x, -5, -4.5, "tan")
        add("6141", x, -6, 4.5, TO)

    # ---- wheels (hang under the floor) ----
    for sx in (1, -1):
        for sz in (1, -1):
            x = 1.5 * sx
            z = 3 * sz
            add("3005", x, 1, z - 0.5 * sz, (LB if sz > 0 else G))
            mount = m.add("2458", pose=at(x=x, y=4, z=z) @ spin(UP, 90 * sx), color=LB)
            rim = m.attach("55981", to=mount.pin[0], by=("socket", 0), slide=10, color=LB)
            m.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    return m


if __name__ == "__main__":
    print(check(build()))
