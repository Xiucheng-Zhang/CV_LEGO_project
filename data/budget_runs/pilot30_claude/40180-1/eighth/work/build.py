from brickagent import ID, Assembly, UP, check, move, spin

Z = spin(UP, 90)  # turn a part so its long axis runs along Z


def build():
    m = Assembly("theater")
    m.add("3036", pose=move(-10, 0, -10) @ Z, color="black")

    # ground floor: grey back wall and side walls
    m.add("3622", pose=move(-40, -24, 60), color="dark bluish grey")
    m.add("3622", pose=move(20, -24, 60), color="dark bluish grey")
    m.add("32000", pose=move(-60, -24, 30) @ Z, color="dark bluish grey")
    m.add("32000", pose=move(40, -24, 30) @ Z, color="dark bluish grey")

    # band between floors
    m.add("3666", pose=move(-10, -32, 60), color="dark blue")
    m.add("3710", pose=move(-60, -32, 10) @ Z, color="dark blue")
    m.add("3710", pose=move(40, -32, 10) @ Z, color="dark blue")

    # upper floor: dark tan masonry
    for x in (-50, -10, 30):
        m.add("98283", pose=move(x, -56, 60), color="dark tan")
    m.add("98283", pose=move(-60, -56, 30) @ Z, color="dark tan")
    m.add("98283", pose=move(40, -56, 30) @ Z, color="dark tan")

    # roof
    m.add("87079", pose=move(-50, -64, 30) @ Z, color="dark blue")
    m.add("87079", pose=move(30, -64, 30) @ Z, color="dark blue")
    mid = m.add("3020", pose=move(-10, -64, 30) @ Z, color="light bluish grey")

    # white sign tower
    m.attach("6091", to=mid.stud.near((-20, -64, 0)), by=("hole", 1),
             orient=ID, color="white")
    return m


if __name__ == "__main__":
    check(build())
