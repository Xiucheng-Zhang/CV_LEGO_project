from brickagent import Assembly, Pose, check, connections

# LDraw rotation matrices (row-major)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
ALONG_Z = (0, 0, -1, 0, 1, 0, 1, 0, 0)      # long axis X -> Z
ALONG_Z2 = (0, 0, 1, 0, 1, 0, -1, 0, 0)     # same, turned the other way
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
NOSE = (1, 0, 0, 0, 0, -1, 0, 1, 0)         # cone tip pointing -Z


def build():
    m = Assembly("super_soarer_mini")

    def put(part, color, x, y, z, rot=I):
        return m.add(part, pose=Pose(rot, (x, y, z)), color=color)

    # fuselage spine
    put("3832", "yellow", 0, -48, 210, ALONG_Z)          # rear spine (upper layer)
    put("3034", "black", 0, -40, 50, ALONG_Z)            # front spine (lower layer)
    # wing spars
    put("3832", "yellow", 100, -40, 150)
    put("3832", "yellow", -100, -40, 150)
    # swept wings resting on the spars
    put("50304", "yellow", 100, -48, 120, ALONG_Z)
    put("50305", "yellow", -100, -48, 120, ALONG_Z2)
    # white wing tips
    put("43723", "white", 200, -48, 140)
    put("43722", "white", -200, -48, 140)
    # nose: brick, bracket and black cone
    put("3003", "yellow", 0, -64, -10)
    put("44728", "white", 0, -72, -20)
    put("3942b", "black", 0, -52, -82, NOSE)
    # canopy
    put("30602", "trans brown", 0, -40, 30, R180)
    # white top stripe
    put("3795", "white", 0, -56, 190, ALONG_Z)
    # tail fin
    put("3622", "yellow", 10, -72, 280, ALONG_Z)
    put("3040b", "yellow", 10, -96, 300)
    put("54200", "trans red", 10, -96, 300)
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    print(len(connections(model).components))
    model.write("model.mpd")
