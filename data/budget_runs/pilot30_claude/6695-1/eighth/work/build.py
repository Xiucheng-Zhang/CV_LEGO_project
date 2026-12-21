from brickagent import Assembly, Pose, check

ROT_Z = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # runs along Z
ROT_Zm = (0, 0, -1, 0, 1, 0, 1, 0, 0)
FLIP = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
IDR = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def P(rot, x, y, z):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


def build():
    m = Assembly("shell tanker")
    # truck
    m.add("3034", pose=P(ROT_Z, 70, -48, -20), color="black")
    m.add("122c01", pose=P(FLIP, 70, -40, -60), color="black")
    m.add("4211", pose=P(IDR, 70, -64, -60), color="red")
    m.add("3823", pose=P(IDR, 70, -112, -70), color="trans clear")
    m.add("4213", pose=P(IDR, 70, -120, -40), color="white")
    # trailer
    m.add("3795", pose=P(ROT_Z, 70, -56, 100), color="yellow")
    m.add("3832", pose=P(ROT_Z, 70, -48, 220), color="black")
    m.add("122c01", pose=P(FLIP, 70, -40, 280), color="black")
    m.add("3020", pose=P(ROT_Z, 70, -56, 200), color="yellow")
    m.add("3009", pose=P(ROT_Z, 60, -80, 100), color="white")
    m.add("3009", pose=P(ROT_Z, 80, -80, 100), color="white")
    m.add("3009", pose=P(ROT_Z, 60, -80, 220), color="white")
    m.add("3009", pose=P(ROT_Z, 80, -80, 220), color="white")
    return m


if __name__ == "__main__":
    check(build())
