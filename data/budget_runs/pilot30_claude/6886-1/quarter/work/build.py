from brickagent import Assembly, Pose, check


def R(*m):
    return tuple(float(v) for v in m)


IDR = R(1, 0, 0, 0, 1, 0, 0, 0, 1)
ROT90 = R(0, 0, -1, 0, 1, 0, 1, 0, 0)      # long axis of a brick -> Z
ROT_Y180 = R(-1, 0, 0, 0, 1, 0, 0, 0, -1)
FACE_REAR = R(1, 0, 0, 0, 0, 1, 0, -1, 0)  # studs point +Z (rearward)


def P(x, y, z, rot=IDR):
    return Pose(rot=rot, t=(float(x), float(y), float(z)))


def build():
    m = Assembly("galactic_peacekeeper")

    # --- keel ---------------------------------------------------------
    m.add("3034", pose=P(0, 0, -2, R(0, 0, 1, 0, 1, 0, -1, 0, 0)), color="blue")
    m.add("4854", pose=P(0, -24, -22, ROT90), color="blue")
    m.add("4854", pose=P(0, -24, 78, ROT90), color="blue")
    m.add("3747a", pose=P(0, -24, -72), color="blue")

    # --- nose ---------------------------------------------------------
    m.add("4856", pose=P(0, -48, -132, ROT_Y180), color="black")
    m.add("4859", pose=P(0, -56, -202), color="black")
    m.add("2450", pose=P(50, -56, -132), color="black")
    m.add("2450", pose=P(-50, -56, -132, R(0, 0, 1, 0, 1, 0, -1, 0, 0)), color="black")

    # --- cockpit tower + canopy --------------------------------------
    m.add("3460", pose=P(0, -32, 8), color="black")          # spine / arm beam
    tower = m.add("4033", pose=P(0, -104, 8), color="blue")
    m.add("4315", pose=P(0, -112, 8), color="blue")
    m.add("2507", pose=P(0, -108, -6), color="trans red")
    m.attach("3855b", to=tower.hinge[0], by=("hinge", 0), orient=P(0, 0, 0), color="trans red")
    m.add("3039p23", pose=P(0, -56, -92, ROT_Y180), color="blue")   # console on the nose wedge
    m.add("3004", pose=P(0, -24, 28), color="blue")                 # keel filler

    # --- rear deck ----------------------------------------------------
    m.add("3020", pose=P(0, -32, 78), color="black")
    m.add("3460", pose=P(0, -40, 88), color="black")
    m.add("3710", pose=P(0, -40, 68), color="black")
    m.add("4625", pose=P(0, -48, 68, ROT_Y180), color="blue")

    # --- side police pods ---------------------------------------------
    m.add("4070", pose=P(70, -64, 88), color="blue")
    m.add("4070", pose=P(-70, -64, 88), color="blue")
    m.add("2468p53", pose=P(-70, -54, -54, R(-1, 0, 0, 0, 0, 1, 0, 1, 0)), color="black")
    m.add("2468p54", pose=P(70, -54, -54, R(0, 0, -1, -1, 0, 0, 0, 1, 0)), color="black")

    # --- rear police box ----------------------------------------------
    m.add("4857", pose=P(0, -88, 82, FACE_REAR), color="blue")
    m.add("2362ap53", pose=P(30, -88, 154, R(0, 0, 1, -1, 0, 0, 0, -1, 0)), color="black")
    m.add("2362ap54", pose=P(-30, -88, 154, R(0, 0, -1, 1, 0, 0, 0, -1, 0)), color="black")
    m.add("4854", pose=P(0, -88, 178, FACE_REAR), color="blue")

    # --- side arms ----------------------------------------------------
    m.add("2450", pose=P(90, -24, 28, ROT_Y180), color="blue")
    m.add("2450", pose=P(-90, -24, 28, R(0, 0, -1, 0, 1, 0, 1, 0, 0)), color="blue")
    return m


if __name__ == "__main__":
    from brickagent import connections, clashes
    model = build()
    print(len(connections(model).components))
    print(clashes(model))
    check(model)
