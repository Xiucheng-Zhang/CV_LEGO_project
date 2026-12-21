from brickagent import Assembly, Pose, check

# LDraw-style orientation matrices (row-major) used by the original model.
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RA = (0, 0, 1, 0, 1, 0, -1, 0, 0)   # long axis along Z; slopes face -X
RB = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # long axis along Z; slopes face +X


def P(x, y, z, rot=I):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def wheels(m, at_pose):
    # 4084 tyres intersect the 122c01 wheels in the collision model, so the wheels go bare.
    return m.add("122c01", pose=at_pose, color="black")


def build():
    m = Assembly("shell_tanker")

    # ---------------- truck ----------------
    m.add("4211", pose=P(70, -64, -60), color="red")
    # chassis spine: rests on the car base's rear row and runs back under the trailer
    m.add("3034", pose=P(70, -64, 60, RA), color="black")
    m.add("3787", pose=P(70, -64, 60), color="black")           # rear mudguard
    wheels(m, P(70, -48, -60, R180))
    wheels(m, P(70, -48, 60, R180))

    # cab front
    m.add("3710", pose=P(70, -64, -90), color="red")
    m.add("4070", pose=P(40, -88, -90), color="white")
    m.add("4070", pose=P(100, -88, -90), color="white")
    m.add("4175", pose=P(70, -88, -90), color="black")
    m.add("3821p60", pose=P(40, -88, -70), color="white")
    m.add("3822p60", pose=P(100, -88, -70), color="white")
    m.add("3823", pose=P(70, -136, -70), color="trans clear")
    m.add("3010", pose=P(70, -88, -10), color="white")          # cab back wall
    m.add("4214", pose=P(70, -136, -10), color="white")
    m.add("4213", pose=P(70, -144, -40), color="white")

    # ---------------- trailer tank ----------------
    # yellow inverted slopes: +X side full length, -X side keeps the original's mid recess
    m.add("3665a", pose=P(80, -88, 50, RB), color="yellow")
    for z in (80, 120, 160, 200, 240, 280, 320):
        m.add("3660b", pose=P(80, -88, z, RB), color="yellow")
    for z in (80, 120, 280, 320):
        m.add("3660b", pose=P(60, -88, z, RA), color="yellow")

    # red stripe
    m.add("3460", pose=P(40, -96, 120, RB), color="red")
    m.add("3460", pose=P(100, -96, 120, RB), color="red")
    m.add("3666", pose=P(40, -96, 260, RB), color="red")
    m.add("3666", pose=P(100, -96, 260, RB), color="red")
    m.add("3710", pose=P(70, -96, 330), color="red")

    # white walls
    m.add("3010", pose=P(70, -120, 50), color="white")
    for x in (40, 100):
        m.add("3009", pose=P(x, -120, 120, RB), color="white")
        m.add("3009", pose=P(x, -120, 240, RB), color="white")
    m.add("3001", pose=P(70, -120, 320), color="white")

    # sloped roof
    for z in (80, 160, 300):
        m.add("3037", pose=P(80, -144, z, RB), color="white")
        m.add("3037", pose=P(60, -144, z, RA), color="white")
    m.add("3038", pose=P(80, -144, 230, RB), color="white")
    m.add("3038", pose=P(60, -144, 230, RA), color="white")
    for z in (120, 260):                                          # filler hatches
        m.add("4032a", pose=P(70, -152, z, RA), color="black")

    # trailer axle
    m.add("3022", pose=P(70, -64, 280), color="black")
    m.add("3787", pose=P(70, -64, 280), color="black")
    wheels(m, P(70, -48, 280, R180))

    return m


if __name__ == "__main__":
    from brickagent import connections, parts

    model = build()
    print(len(parts(model)), "parts;", len(connections(model).components), "components")
    check(model)
