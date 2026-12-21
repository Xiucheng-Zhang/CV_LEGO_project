from brickagent import Assembly, Pose

ID3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
ALONG_Z = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # local X -> global Z
ALONG_Z_R = (0, 0, 1, 0, 1, 0, -1, 0, 0)  # local X -> global -Z
TURN = (-1, 0, 0, 0, 1, 0, 0, 0, -1)     # 180 degrees about Y


def P(x, y, z, rot=ID3):
    return Pose(tuple(float(v) for v in rot), (float(x), float(y), float(z)))


def build():
    m = Assembly("formula 1")
    DBG, Y = "dark bluish grey", "yellow"

    # chassis
    m.add("3035", pose=P(0, 0, 0, ALONG_Z), color=DBG)
    m.add("3666", pose=P(0, 0, -130), color=DBG)
    m.add("3666", pose=P(0, 0, 110), color=DBG)
    m.add("2445", pose=P(0, -8, -100, ALONG_Z), color=DBG)
    m.add("3795", pose=P(0, -8, 80, ALONG_Z), color=Y)

    # front wing with sloped end plates
    m.add("3666", pose=P(0, 0, -210), color=Y)
    m.add("54200", pose=P(-50, 0, -210), color=Y)
    m.add("54200", pose=P(50, 0, -210), color=Y)

    # wheels
    for z in (-140, 120):
        m.add("2458", pose=P(50, -24, z, ALONG_Z), color="light bluish grey")
        m.add("2458", pose=P(-50, -24, z, ALONG_Z_R), color="light bluish grey")
        for x, rot in ((80, (0, 0, 1, 0, 1, 0, -1, 0, 0)), (-80, (0, 0, -1, 0, 1, 0, 1, 0, 0))):
            m.add("55981", pose=P(x, -14, z, rot), color="light bluish grey")
            m.add("30648", pose=P(x, -14, z, rot), color="rubber black")

    # nose and raised cockpit surround
    m.add("3298", pose=P(0, -32, -170), color=Y)
    m.add("3010", pose=P(0, -32, -70), color=Y)
    m.add("3034", pose=P(0, -40, -100, ALONG_Z), color=Y)

    m.add("3068b", pose=P(0, -16, 0), color="dark red")

    # side pods
    m.add("30414", pose=P(30, -24, -20, ALONG_Z), color=DBG)
    m.add("30414", pose=P(-30, -24, -20, ALONG_Z_R), color=DBG)
    m.add("41769", pose=P(40, -32, -20, TURN), color=Y)
    m.add("41770", pose=P(-40, -32, -20, TURN), color=Y)

    # engine cover
    m.add("3004", pose=P(0, -32, 110), color="black")
    m.add("3020", pose=P(0, -40, 140, ALONG_Z), color=Y)

    # rear wing
    m.add("3004", pose=P(0, -64, 170), color="black")
    m.add("43722", pose=P(30, -72, 180, (0, 0, 1, 0, 1, 0, -1, 0, 0)), color=Y)
    m.add("43723", pose=P(-30, -72, 180, (0, 0, -1, 0, 1, 0, 1, 0, 0)), color=Y)
    return m


if __name__ == "__main__":
    from brickagent import check, connections, view
    model = build()
    check(model)
    print("components", len(connections(model).components))
    view(model, "preview.png")
