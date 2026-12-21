from brickagent import Assembly, Pose, spin, move

# Panel is built flat in its own frame (studs toward -Y = picture side),
# 12 studs wide (X) by 16 rows (Z, +Z = top of the picture), then tilted 60 deg.
LEG_YAW = 32.6733
LEG_SLIDE = -99.5
ZS = -10


def P(rot, x, y, z):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


R0 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RY90 = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # local X -> -Z
RYm90 = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # local X -> +Z


def panel(leg_yaw=LEG_YAW, leg_slide=LEG_SLIDE, zs=ZS):
    m = Assembly("panel")
    # base: four white 4x12 plates stacked along Z
    base = [m.add("3029", pose=P(R0, 0, 0, -80 * k), color="white") for k in range(4)]
    # back: two 1x16 bricks tie the four plates together
    for x in (-110, 110):
        m.add("2465", pose=P(RYm90, x, 8, -120), color="white")
    # picture: red corners under white rounded dome corners
    m.add("3031", pose=P(R0, -80, -8, 0), color="red")
    m.add("3031", pose=P(R0, 80, -8, 0), color="red")
    m.add("30565", pose=P(R180, -60, -16, -20), color="white")
    m.add("30565", pose=P(RYm90, 60, -16, -20), color="white")
    # visor: centre band plus two tapering cheek pieces
    m.add("87079", pose=P(R0, 0, -8, -100), color="black")
    m.add("65426", pose=P(R0, -60, -8, -120), color="black")
    m.add("65429", pose=P(R0, 60, -8, -120), color="black")
    # stand: spacer plate on the back, two locking hinges, two axle legs
    m.add("4477", pose=P(R0, 0, 8, zs), color="white")
    for x in (-30, 30):
        h = m.add("44301a", pose=P(RY90, x, 16, zs - 10), color="white")
        arm = m.attach("30553", to=h.hinge[0], by=("hinge", 0), yaw=leg_yaw, color="white")
        m.attach("23948", to=arm.cross[0], by=("axle", 0), slide=leg_slide,
                 color="light bluish grey")
    return m


def build(leg_yaw=LEG_YAW, leg_slide=LEG_SLIDE, zs=ZS):
    model = Assembly("stormtrooper")
    model.add(panel(leg_yaw, leg_slide, zs), pose=spin((1, 0, 0), 60))
    return model


if __name__ == "__main__":
    from brickagent import check, connections
    m = build()
    print(len(connections(m).components))
    check(m)
