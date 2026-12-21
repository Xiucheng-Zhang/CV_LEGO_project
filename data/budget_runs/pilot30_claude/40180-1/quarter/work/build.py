from brickagent import Assembly, UP, move, spin, check, connections

# LDraw coordinates: X/Z horizontal on a 20 LDU stud grid, -Y up.
# Building columns x = -60..40, rows z = -20..60; sidewalk rows z = -80..-40.

BRICK, PLATE = 24, 8


def build():
    m = Assembly("theater")

    def put(part, x, y, z, color, along_z=False):
        pose = move(x, y, z) @ spin(UP, 90) if along_z else move(x, y, z)
        return m.add(part, pose=pose, color=color)

    # base
    put("3036", -10, 0, -10, "black", along_z=True)

    # sidewalk
    put("3023b", -50, -8, -80, "green")
    put("3023b", 30, -8, -80, "green")
    put("3666", -10, -8, -60, "light bluish grey")

    # ground floor, lower course (y -24..0)
    ya = -24
    put("3622", -40, ya, 60, "dark bluish grey")
    put("3622", 20, ya, 60, "dark bluish grey")
    for x in (-60, 40):
        put("32000", x, ya, 30, "dark bluish grey", along_z=True)
        put("3065", x, ya, -10, "trans clear", along_z=True)

    # ground floor, upper course (y -48..-24)
    yb = ya - BRICK
    for x in (-50, 30):
        put("98283", x, yb, -20, "dark tan")
    for x in (-60, 40):
        put("98283", x, yb, 10, "dark tan", along_z=True)
    for x in (-50, -10, 30):
        put("98283", x, yb, 60, "dark tan")

    # marquee over the entrance, and first floor deck
    yf = yb - PLATE
    put("3020", -10, yf, -30, "light bluish grey")
    for x in (-50, -10, 30):
        put("3020", x, yf, 30, "light bluish grey", along_z=True)

    # second storey (y -80..-56)
    yc = yf - BRICK
    for x in (-60, 40):
        put("3065", x, yc, 10, "trans clear", along_z=True)
        put("98283", x, yc, 50, "dark tan", along_z=True)
    for x in (-30, 10):
        put("98283", x, yc, 60, "dark tan")
    put("3004", -20, yc, 10, "medium blue", along_z=True)

    # roof
    yr = yc - PLATE
    for x in (-50, 30):
        put("87079", x, yr, 30, "dark blue", along_z=True)
    put("3068b", -10, yr, 50, "dark blue")

    # tower and sign
    put("3004", -10, yc - BRICK, 0, "medium blue")
    put("87087", -20, yf - BRICK, -20, "white")
    put("6091", -20, yc - BRICK - 16, 0, "white")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    print("components", len(connections(model).components))
    model.write("model.mpd")
