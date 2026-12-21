from brickagent import Assembly, Pose, check

TAN, DBG, LBG, GREEN, BLACK = "tan", "dark bluish grey", "light bluish grey", "sand green", "black"

# LDraw rotation matrices (row-major)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)      # long axis along Z
RZ2 = (0, 0, -1, 0, 1, 0, 1, 0, 0)     # long axis along Z, reversed


def put(model, part, color, x, y, z, rot=I):
    return model.add(part, pose=Pose(rot, (x, y, z)), color=color)


def build():
    m = Assembly("brandenburg gate")

    # --- base: 26 x 10 dark bluish grey plates (as in the original) ---
    put(m, "3033", DBG, 0, -8, 0, RZ2)
    put(m, "3030", DBG, 100, -8, 0, RZ2)
    put(m, "3033", DBG, 200, -8, 0, RZ2)
    put(m, "3030", DBG, -100, -8, 0, RZ)
    put(m, "3033", DBG, -200, -8, 0, RZ)

    # --- gate: six 1x2 pillars, two bricks tall ---
    for x in (-110, -70, -30, 30, 70, 110):
        put(m, "3245a", TAN, x, -56, 40, RZ)
        put(m, "3245a", TAN, x, -104, 40, RZ)
    # frieze
    for x in (-60, 60):
        put(m, "2456", TAN, x, -128, 40)
    # cornice, full depth
    for x in (-60, 60):
        for z in (20, 60):
            put(m, "3795", TAN, x, -136, z, R180)
    # attic
    for x in (-40, 40):
        put(m, "3001", TAN, x, -160, 40)
    # green roof stripe on the attic and quadriga block
    for x in (-60, -20, 20, 60):
        put(m, "3069b", GREEN, x, -168, 30)
    put(m, "4733", LBG, 10, -184, 50)

    # --- side wings: colonnade box of spindled fences under a roof ---
    for s in (-1, 1):
        put(m, "30055", TAN, s * 130, -56, 40, RZ)
        put(m, "30055", TAN, s * 230, -56, 40, RZ)
        put(m, "30055", TAN, s * 180, -56, 10)
        put(m, "30055", TAN, s * 180, -56, 70, R180)
        for z in (20, 60):
            put(m, "3795", TAN, s * 180, -64, z)
        for x in (160, 200):
            put(m, "3069b", GREEN, s * x, -72, 30)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
