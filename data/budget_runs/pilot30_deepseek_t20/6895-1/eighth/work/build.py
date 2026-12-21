from brickagent import Assembly, UP, check, spin, view


def build():
    model = Assembly("model")

    base = model.add("3034", color="black", pose=spin(UP, 90))

    wheels = [
        (-1, 270, -70, "blue"),
        (1, 90, -70, "blue"),
        (-1, 270, 70, "black"),
        (1, 90, 70, "black"),
    ]
    for side, yaw, z, bracket_color in wheels:
        hole = base.hole.near((10 * side, 8, z))
        bracket = model.attach(
            "2444", to=hole, by=("open", 0), yaw=yaw, color=bracket_color
        )
        pin = model.attach(
            "3673", to=bracket.socket[0], by=("pin", 0),
            color="light grey", slide=-10,
        )
        model.attach(
            "2515a", to=pin.pin[1], by=("socket", 0),
            color="black", slide=-14,
        )

    body = model.attach("3001", to=base.stud[8], by=("hole", 0), color="blue")
    slope = model.attach(
        "3037", to=body.stud.near((0, -24, 40)), by=("hole", 0),
        yaw=0, color="blue",
    )

    hinge = model.attach(
        "4315", to=body.stud[1], by=("hole", 1), yaw=90, color="black"
    )
    model.attach(
        "2507", to=hinge.hinge[0], by=("hinge", 0),
        yaw=180, flip=True, color="trans red",
    )

    model.attach("6141", to=slope.stud[2], by=("tube", 0), color="trans red")
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "render.png", az=30, el=25)
