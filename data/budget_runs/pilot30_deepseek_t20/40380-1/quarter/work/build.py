from brickagent import Assembly, UP, at, spin, check, ID

X = (1, 0, 0)


def build():
    m = Assembly("sheep")
    m.add("3958", color="black")                      # ground plate 6x6
    for sx in (-1.5, 1.5):                            # legs: two round plates each
        for sz in (-0.5, 0.5):
            m.add("6141", pose=at(x=sx, y=-1, z=sz), color="white")
            m.add("6141", pose=at(x=sx, y=-2, z=sz), color="white")
    m.add("3020", pose=at(x=0, y=-3, z=0), color="white")   # body floor (2x4)
    wool = {}
    for li, yy in ((0, -8), (1, -13)):                # two layers of wool bricks
        for sx in (-1, 1):
            wool[(li, sx, 0)] = m.add("22885", pose=at(x=sx, y=yy, z=-0.5), color="white")
            wool[(li, sx, 1)] = m.add("22885", pose=at(x=sx, y=yy, z=0.5) @ spin(UP, 180),
                                     color="white")
    cap = m.add("3020", pose=at(x=0, y=-14, z=0), color="white")
    for k in (0, 3, 4, 7):                            # woolly bumps on the top
        m.attach("98138", to=cap.stud[k], by=("tube", 0), orient=ID, color="white")
    # face: grey plate on the front, studs facing forward, eyes on it
    back = wool[(1, -1, 0)]
    face = m.attach("3021", to=back.open[2], by=("hole", 0), orient=spin(X, 90),
                    color="light bluish grey")
    m.attach("98138pz1", to=face.stud[0], by=("tube", 0), orient=spin(X, 90), color="black")
    m.attach("98138pz1", to=face.stud[2], by=("tube", 0), orient=spin(X, 90), color="black")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
