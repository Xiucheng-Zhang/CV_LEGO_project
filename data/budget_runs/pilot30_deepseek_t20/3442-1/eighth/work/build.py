from brickagent import Assembly


def build():
    model = Assembly("truck")
    chassis = model.add("2465", color="light grey")

    for stud_index in (2, 13):
        axle = model.attach(
            "6157", to=chassis.hole[stud_index], by=("stud", 0), color="black", yaw=90
        )
        for hinge_index in (0, 1):
            rim = model.attach(
                "6014a", to=axle.hinge[hinge_index], by=("hinge", 0), color="white"
            )
            model.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="black")

    for stud_index, hole_index in ((5, 1), (10, 2)):
        model.attach(
            "3010", to=chassis.stud[stud_index], by=("hole", hole_index), color="red"
        )

    return model


if __name__ == "__main__":
    from brickagent import check, connections, view

    model = build()
    check(model)
    print("components:", len(connections(model).components))
    view(model, "render.png", az=30, el=25)
