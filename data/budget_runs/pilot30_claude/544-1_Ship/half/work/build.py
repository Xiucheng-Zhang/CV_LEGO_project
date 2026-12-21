from brickagent import Assembly, Pose, check, connections

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R = (0, 0, 1, 0, 1, 0, -1, 0, 0)  # quarter turn about the vertical

# (part, color, x, y, z, rotation) in LDraw units; y is the top face of each brick
PARTS = [
    # keel
    *[("3001", "blue", x, 0, 0, I) for x in (-180, -40, 100)],
    # yellow hull band, two 2-wide rows
    *[("3001", "yellow", x, -24, z, I) for x in (-60, 20, 100, 180) for z in (20, -20)],
    *[("3002", "yellow", x, -24, z, I) for x in (-130, -190) for z in (20, -20)],
    # red gunwale and stern
    *[("3008", "red", -200, -48, z, I) for z in (30, -30)],
    *[("3009", "red", -60, -48, z, I) for z in (30, -30)],
    *[("3010", "red", x, -48, z, I) for x in (40, 120) for z in (30, -30)],
    *[("3001", "red", x, -48, 0, R) for x in (180, 220)],
    # bow
    ("3002", "red", -270, -48, 0, I),
    *[("3010", "blue", -300, -72, z, I) for z in (10, -10)],
    ("3001", "blue", -240, -72, 0, R),
    ("3002", "blue", -330, -96, 0, I),
    ("3010", "yellow", -240, -96, 10, I),
    *[("3137c05", "black", x, -120, 0, R) for x in (-260, -220)],
    # mast
    *[("3004", "yellow", -210, y, 0, R) for y in (-144, -168, -192, -216, -240)],
    ("3010", "yellow", -210, -264, 0, R),
    ("3004", "yellow", -210, -288, 0, R),
    *[("3005", "red", -210, -288, z, I) for z in (30, -30)],
    *[("3004", "yellow", -210, y, 0, R) for y in (-312, -336)],
    # cabin
    ("3853", "white", 90, -120, 0, R),
    ("3853", "white", 140, -120, -30, I),
    ("3853", "white", 140, -120, 30, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
    *[("3001", "white", 200, y, 0, R) for y in (-72, -96)],
    ("3003", "white", 200, -120, 0, I),
    *[("3034", "red", 140, -128, z, I) for z in (20, -20)],
    *[("3001", "red", 140, -152, z, I) for z in (20, -20)],
    ("3003", "red", 120, -176, 0, I),
]


def build():
    model = Assembly("ship")
    for part, color, x, y, z, rot in PARTS:
        model.add(part, pose=Pose(rot=rot, t=(x, y, z)), color=color)
    return model


if __name__ == "__main__":
    m = build()
    check(m)
    print("components", len(connections(m).components))
