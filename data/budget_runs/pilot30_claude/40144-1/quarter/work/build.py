from brickagent import Assembly, UP, move, spin, check

BRICK = 24
PLATE = 8


def build():
    m = Assembly("store")
    R = spin(UP, 90)

    def put(part, x, surface, z, color, h, rot=False):
        pose = move(x, surface - h, z)
        if rot:
            pose = pose @ R
        return m.add(part, pose=pose, color=color)

    # base
    put("3030", 10, 8, 50, "black", PLATE)
    put("3030", 10, 8, -30, "black", PLATE)
    s0 = 0  # top of base

    # course 1: white walls, yellow door posts
    put("3010", -80, s0, 30, "white", BRICK, rot=True)
    put("3010", 100, s0, 30, "white", BRICK, rot=True)
    put("3010", -50, s0, 80, "white", BRICK)
    put("3010", 30, s0, 80, "white", BRICK)
    put("32000", 90, s0, 80, "white", BRICK)
    put("3005", -20, s0, 0, "yellow", BRICK)
    put("3005", 40, s0, 0, "yellow", BRICK)
    put("3004", -50, s0, 0, "blue", BRICK)
    put("3004", 70, s0, 0, "blue", BRICK)
    s1 = s0 - BRICK  # -32

    # blue stripe ring
    put("3666", -30, s1, 0, "blue", PLATE)
    put("3710", 70, s1, 0, "blue", PLATE)
    put("3710", -80, s1, 50, "blue", PLATE, rot=True)
    put("3710", 100, s1, 50, "blue", PLATE, rot=True)
    put("3710", -30, s1, 80, "blue", PLATE)
    put("3710", 50, s1, 80, "blue", PLATE)
    s2 = s1 - PLATE  # -40

    # blue box
    put("3001", -50, s2, 30, "blue", BRICK, rot=True)
    put("3001", 70, s2, 30, "blue", BRICK, rot=True)
    m.add("30414", pose=move(10, s2 - BRICK, 0) @ spin(UP, 180), color="blue")
    put("30414", 10, s2, 60, "blue", BRICK)
    s3 = s2 - BRICK
    for x in (-50, -10, 30, 70):
        put("87079", x, s3, 30, "blue", PLATE, rot=True)

    # white tiles on the exposed ring
    put("2431", -50, s2, 80, "white", PLATE)
    put("63864", 20, s2, 80, "white", PLATE)
    put("63864", 80, s2, 80, "white", PLATE)
    put("63864", -80, s2, 20, "white", PLATE, rot=True)
    put("63864", 100, s2, 20, "white", PLATE, rot=True)

    # front yard
    put("3623", -60, s0, -60, "green", PLATE)
    put("3623", 80, s0, -60, "green", PLATE)
    put("59900", -80, s0, -20, "green", BRICK)
    put("59900", 100, s0, -20, "green", BRICK)
    return m


if __name__ == "__main__":
    m = build()
    check(m)
