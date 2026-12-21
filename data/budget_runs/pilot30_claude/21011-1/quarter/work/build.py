from brickagent import Assembly, UP, move, spin, check

TAN = "tan"
DG = "dark bluish grey"
LG = "light bluish grey"
SG = "sand green"
R90 = spin(UP, 90)


def build():
    m = Assembly("brandenburg_gate")

    def put(part, x, y, z, color, rot=False):
        pose = move(x, y, z) @ R90 if rot else move(x, y, z)
        return m.add(part, pose=pose, color=color)

    # --- base: 26x10 studs of dark grey plates (top at y=-8)
    for x, part in ((-200, "3033"), (-100, "3030"), (0, "3033"), (100, "3030"), (200, "3033")):
        put(part, x, -8, 0, DG, rot=True)

    # light grey pavement strips in front of and behind the gate
    for x in (-60, 60):
        for z in (-10,):
            put("3666", x, -16, z, LG)

    # --- gate: 6 pillars, each a front and back round column 4 bricks tall
    for x in (-70, -30, 30, 70):
        for z in (10, 70):
            for k in range(4):
                put("3062b", x, -32 - 24 * k, z, TAN)
    # end pillars: solid 1x2x2 bricks
    for x in (-110, 110):
        for z in (20, 60):
            for k in range(2):
                put("3245a", x, -56 - 48 * k, z, TAN, rot=True)
    # entablature: 2x6 plates tying the columns
    for x in (-60, 60):
        for z in (20, 60):
            put("3795", x, -112, z, TAN)
    # attic block
    for x in (-60, 60):
        put("2456", x, -136, 40, TAN)
    # raised centre block with green top
    put("3001", 0, -160, 40, TAN)
    for x in (-30, 30):
        put("3069b", x, -168, 40, SG, rot=True)
    put("3069b", 0, -168, 50, SG)
    put("3069b", -50, -144, 40, SG, rot=True)
    put("3069b", 50, -144, 40, SG, rot=True)
    # quadriga on a centred jumper
    put("3794a", 0, -168, 30, TAN)
    put("4733", 0, -192, 30, LG)

    # --- wings
    for s in (-1, 1):
        cx = 180 * s
        put("30055", cx - 50, -56, 40, TAN, rot=True)
        put("30055", cx + 50, -56, 40, TAN, rot=True)
        put("30055", cx, -56, 70, TAN)
        put("30055", cx - 30, -56, -20, TAN, rot=True)
        put("30055", cx + 30, -56, -20, TAN, rot=True)
        put("30055", cx, -56, -70, TAN)
        put("3795", cx, -64, 20, TAN)
        put("3795", cx, -64, 60, TAN)
        put("3020", cx, -64, -20, TAN)
        put("3020", cx, -64, -60, TAN)
        put("3795", cx, -72, 40, TAN)  # raised roof ridge over the front block
        # green ridge; the middle tiles also lock the two rear roof plates together
        put("3069b", cx, -72, -70, SG)
        put("3069b", cx, -72, -10, SG)
        for gx in (cx - 10, cx + 10):
            put("3069b", gx, -72, -40, SG, rot=True)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
