from brickagent import Assembly, UP, check, move, spin, connections

X = (1, 0, 0)


def build():
    m = Assembly("brickhead")
    m.add("3958", color="black")
    m.add("3001", pose=move(0, -24, 0) @ spin(UP, 90), color="dark bluish grey")
    m.add("3010pzl", pose=move(0, -48, -30), color="dark bluish grey")
    m.add("3010pzl", pose=move(0, -48, 30) @ spin(UP, 180), color="dark bluish grey")
    m.add("3010", pose=move(0, -72, -30), color="light bluish grey")
    m.add("3031", pose=move(0, -80, 0), color="light bluish grey")
    # head core
    m.add("22885", pose=move(0, -120, -30), color="light bluish grey")
    m.add("22885", pose=move(0, -120, 30) @ spin(UP, 180), color="light bluish grey")
    face = spin(X, 90)
    m.add("3020", pose=move(0, -100, -48) @ face, color="tan")
    for x in (-30, 30):
        m.add("98138pz1", pose=move(x, -110, -56) @ face, color="black")
    m.add("3020", pose=move(0, -100, 48) @ spin(UP, 180) @ face, color="reddish brown")
    for sx, ang in ((1, 90), (-1, -90)):
        r = spin(UP, ang)
        m.add("22885", pose=move(30 * sx, -120, 0) @ r, color="light bluish grey")
        m.add("3020", pose=move(48 * sx, -100, 0) @ r @ face, color="reddish brown")
    return m


if __name__ == "__main__":
    m = build()
    print(len(connections(m).components))
    check(m)
