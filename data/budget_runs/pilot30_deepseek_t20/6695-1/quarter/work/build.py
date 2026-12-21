from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("model")

    chassis = model.add("3832", pose=spin(UP, 90), color="black")
    mid = model.attach(
        "3034",
        to=chassis.stud.near((10, 0, 50)),
        by=("hole", 0),
        orient=spin(UP, 90),
        color="black",
    )
    rear = model.attach(
        "3795",
        to=mid.stud.near((10, -12, 190)),
        by=("hole", 0),
        orient=spin(UP, 90),
        color="yellow",
    )

    for z in (-70, 10):
        model.attach(
            "122c01",
            to=chassis.hole.near((10, 8, z)),
            by=("stud", 2),
            orient=ID,
            color="black",
        )

    plate = model.attach(
        "3022",
        to=rear.hole.near((10, -8, 250)),
        by=("stud", 2),
        orient=ID,
        color="black",
    )
    plate = model.attach(
        "3022",
        to=plate.hole.near((10, 8, 250)),
        by=("stud", 2),
        orient=ID,
        color="black",
    )
    model.attach(
        "122c01",
        to=plate.hole.near((10, 8, 250)),
        by=("stud", 2),
        orient=ID,
        color="black",
    )

    cab = model.attach(
        "4211",
        to=chassis.stud.near((10, 0, -90)),
        by=("hole", 6),
        orient=ID,
        color="red",
    )
    door_left = model.attach(
        "3822p60",
        to=cab.stud.near((-30, -16, -70)),
        by=("hole", 0),
        orient=ID,
        color="white",
    )
    model.attach(
        "3821p60",
        to=cab.stud.near((30, -16, -70)),
        by=("hole", 0),
        orient=ID,
        color="white",
    )
    windscreen = model.attach(
        "3823",
        to=door_left.stud.near((-30, -40, -70)),
        by=("hole", 1),
        orient=ID,
        color="trans clear",
    )
    model.attach(
        "4213",
        to=windscreen.open.near((-30, -88, -70)),
        by=("hole", 0),
        orient=ID,
        color="white",
    )

    for z, support, y, right_hole in (
        (50, mid, -8, 7),
        (130, mid, -8, 7),
        (250, rear, -16, 2),
    ):
        right = model.attach(
            "3660b",
            to=support.stud.near((10, y, z)),
            by=("hole", 0),
            orient=ID,
            color="yellow",
        )
        model.attach(
            "3037",
            to=right.stud.near((30, y + 8, z)),
            by=("hole", right_hole),
            orient=spin(UP, -90),
            color="white",
        )

        left = model.attach(
            "3660b",
            to=support.stud.near((-10, y, z)),
            by=("hole", 1),
            orient=ID,
            color="yellow",
        )
        model.attach(
            "3037",
            to=left.stud.near((-30, y + 8, z)),
            by=("hole", 7 - right_hole),
            orient=spin(UP, 90),
            color="white",
        )

    model.attach(
        "3660b",
        to=mid.stud.near((10, -8, 90)),
        by=("hole", 0),
        orient=ID,
        color="yellow",
    )

    return model


if __name__ == "__main__":
    from brickagent import check, view

    model = build()
    check(model)
    for az in (30, 120, 210, 300):
        view(model, f"final_{az}.png", az=az, el=25)
