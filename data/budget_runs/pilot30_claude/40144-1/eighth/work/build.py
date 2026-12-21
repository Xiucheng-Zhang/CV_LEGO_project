from brickagent import Assembly, UP, move, spin, check

R90 = spin(UP, 90)
R180 = spin(UP, 180)


def build():
    m = Assembly("toy_store")
    # base: two black 4x10 plates (top surface at y=0)
    m.add("3030", pose=move(10, 0, -30), color="black")
    m.add("3030", pose=move(10, 0, 50), color="black")

    # ground-floor white walls (y -24..0); side walls bridge the two base plates
    m.add("3010", pose=move(-80, -24, 30) @ R90, color="white")
    m.add("3010", pose=move(100, -24, 30) @ R90, color="white")
    m.add("3010", pose=move(-50, -24, 80), color="white")
    m.add("3010", pose=move(30, -24, 80), color="white")
    m.add("32000", pose=move(90, -24, 80), color="white")

    # white plate ring on top of the walls (y -32..-24)
    m.add("3020", pose=move(-70, -32, 50) @ R90, color="white")
    m.add("3020", pose=move(90, -32, 50) @ R90, color="white")
    m.add("3795", pose=move(10, -32, 70), color="white")

    # blue store block, two bricks tall, 8x2
    m.add("3001", pose=move(-30, -56, 30), color="blue")
    m.add("3001", pose=move(50, -56, 30), color="blue")
    left = m.add("30414", pose=move(-30, -80, 20), color="blue")
    m.add("30414", pose=move(50, -80, 20), color="blue")
    # red sign rail on the facade's side studs, centred over the doorway
    m.attach("32028", to=left.open[3], by=("hole", 0), align=((1, 0, 0), (1, 0, 0)), color="red")

    # blue roof tiles
    for x in (-30, 50):
        m.add("87079", pose=move(x, -88, 30), color="blue")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
