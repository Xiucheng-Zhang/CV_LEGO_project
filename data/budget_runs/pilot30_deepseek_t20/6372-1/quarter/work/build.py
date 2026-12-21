from brickagent import Assembly, at, spin, UP, check, view, connections, parts


def build():
    m = Assembly("townhouse")
    base = m.add("3857", color="green")                # green baseplate = lawn

    # ---- main house: 5 wide (x) x 3 deep (z), 4 bricks tall ----
    for y in (-3, -6, -9, -12):                        # front wall (z = -1.5)
        m.add("3004", pose=at(x=-2, y=y, z=-1.5), color="blue")
        m.add("3004", pose=at(x=2, y=y, z=-1.5), color="blue")
    m.add("3081bc01", pose=at(x=0, y=-6, z=-1.5), color="yellow")     # door
    m.add("3081bc01", pose=at(x=0, y=-12, z=-1.5), color="yellow")    # upper window
    for y in (-3, -6, -9, -12):                        # back wall (z = 1.5)
        m.add("3009", pose=at(x=0, y=y, z=1.5), color="blue")
    for x in (-2.5, 2.5):                              # side walls (x = +/-2.5)
        for y in (-3, -6, -9, -12):
            m.add("3004", pose=at(x=x, y=y, z=0) @ spin(UP, 90), color="blue")

    # ---- red gable roof, ridge along X: three stepped tiers ----
    for x in (-1.5, 1.5):                              # tier 1 (45 deg 3x2)
        m.add("3038", pose=at(x=x, y=-15, z=-0.5), color="red")
        m.add("3038", pose=at(x=x, y=-15, z=0.5) @ spin(UP, 180), color="red")
    for x in (-1, 1):                                  # tier 2 (45 deg 2x2)
        m.add("3039", pose=at(x=x, y=-18, z=-0.5), color="red")
        m.add("3039", pose=at(x=x, y=-18, z=0.5) @ spin(UP, 180), color="red")
    m.add("3300", pose=at(x=0, y=-21, z=0), color="red")   # ridge cap

    # ---- chimney, back-right, rising above the roof ----
    for y in (-3, -6, -9, -12, -15):
        m.add("3004", pose=at(x=3, y=y, z=2.5), color="red")
    m.add("3062b", pose=at(x=3.5, y=-18, z=2.5), color="black")

    # ---- single storey wing on the right (x 3..7) ----
    for y in (-3, -6):
        m.add("3010", pose=at(x=5, y=y, z=-1.5), color="blue")
        m.add("3010", pose=at(x=5, y=y, z=1.5), color="blue")
    m.add("3031", pose=at(x=5, y=-7, z=0), color="red")   # flat red roof

    # ---- garden: mailbox, lounge seats, plants, parasol ----
    post = m.attach("3005", to=base.stud.near((-260, 0, -100)), by=("hole", 0), color="blue")
    m.attach("4345ap03", to=post.stud[0], by=("hole", 0), color="yellow")
    for sx, sz in ((60, -140), (140, -140)):
        m.attach("4079", to=base.stud.near((sx, 0, sz)), by=("hole", 0), color="white")
    for fx, fz in ((-100, -60), (-140, -100), (-60, -100), (-180, -60), (-100, -140)):
        m.attach("3741a", to=base.stud.near((fx, 0, fz)), by=("tube", 0), color="green")
    pole = m.attach("3957a", to=base.stud.near((220, 0, -60)), by=("tube", 0),
                    color="light grey")
    m.attach("3960p04", to=pole.bar[0], by=("cross", 0), color="white", slide=40)

    return m


if __name__ == "__main__":
    model = build()
    print("pieces:", len(parts(model)))
    print("components:", len(connections(model).components))
    try:
        check(model)
        print("check OK")
    except Exception as e:
        print("check:", e)
    view(model, "render.png", az=30, el=25)
