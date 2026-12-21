from brickagent import Assembly, at, spin, UP, ID, parts, connections, check


def build():
    m = Assembly("helicopter")
    R, G, C, Y = "red", "light grey", "trans clear", "yellow"

    # ---------------- fuselage (2 wide) ----------------
    deck = m.add("3795", color=R, pose=at(0, 0, 0))         # 2x6 belly plate, x[-3..3]

    m.add("3001", color=R, pose=at(-1, -3, 0))              # 2x4   x[-3..1]
    m.add("3010", color=R, pose=at(3, -3, -0.5))            # 1x4   x[1..5]
    m.add("3010", color=R, pose=at(3, -3, 0.5))

    m.add("3004", color=C, pose=at(-2, -6, -0.5))           # windscreen
    m.add("3004", color=C, pose=at(-2, -6, 0.5))
    m.add("3004", color=R, pose=at(0, -6, -0.5))            # cabin roof
    m.add("3004", color=R, pose=at(0, -6, 0.5))
    m.add("3004", color=R, pose=at(2, -6, -0.5))
    m.add("3004", color=R, pose=at(2, -6, 0.5))
    t1 = m.add("3008", color=R, pose=at(7, -6, -0.5))       # tail boom
    m.add("3008", color=R, pose=at(7, -6, 0.5))

    # ---------------- engine and main rotor ----------------
    e1 = m.add("3622", color=R, pose=at(0.5, -9, -0.5))
    m.add("3622", color=R, pose=at(0.5, -9, 0.5))
    m.attach("3461", color=Y, to=e1.stud[1], by=("hole", 9))  # yellow 4-blade rotor

    # ---------------- tail fin ----------------
    fin1 = m.attach("3004", color=R, to=t1.stud[-1], by=("hole", 0))
    m.attach("3004", color=R, to=fin1.stud[1], by=("hole", 0))

    # ---------------- landing skids ----------------
    for zc in (-0.5, 0.5):
        m.add("3005", color=R, pose=at(-2.5, 1, zc))         # front strut
        m.add("3005", color=R, pose=at(1.5, 1, zc))          # back strut
        m.add("3460", color=R, pose=at(0, 4, zc))            # skid rail

    return m


if __name__ == "__main__":
    model = build()
    print("parts", len(parts(model)))
    print("components", len(connections(model).components))
    check(model)
