from brickagent import Assembly, UP, check, move, spin

R90 = spin(UP, 90)


def axle(model, z, y, tyre):
    """6249 brick with pins, two silver rims and two tyres."""
    b = model.add("6249", pose=move(0, y, z), color="dark bluish grey")
    for i, flip in ((0, False), (1, True)):
        rim = model.attach("51377", to=b.pin[i], by=("socket", 0), flip=flip, color="metallic silver")
        model.attach(tyre, to=rim.fixed[0], by=("fixed", 0), color="rubber black")
    return b


def build():
    m = Assembly("truck and trailer")
    # truck frame (front = -Z)
    axle(m, -40, -24, "30648")
    axle(m, 120, -24, "30648")
    m.add("2445", pose=move(0, -32, 40) @ R90, color="black")

    # cab
    m.add("3010", pose=move(0, -56, -70), color="red")
    m.add("3032", pose=move(0, -64, -40), color="red")
    for x in (-50, 50):
        m.add("3010", pose=move(x, -88, -40) @ R90, color="red")
    m.add("4176", pose=move(0, -136, -50), color="trans brown")
    roof = m.add("3032", pose=move(0, -144, -40), color="red")
    # back wall: a 4x6 plate standing on a bracket under the roof
    bracket = m.attach("2436a", to=roof.hole.near((10, -136, -10)), by=("stud", 0),
                       orient=spin(UP, 180), color="red")
    m.attach("3032", to=bracket.open[1], by=("hole", 12), orient=spin((1, 0, 0), -90), color="red")

    # trailer
    m.add("3029", pose=move(0, -40, 260) @ R90, color="black")
    m.add("3035", pose=move(0, -32, 440) @ R90, color="black")
    axle(m, 500, -24, "30648")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
