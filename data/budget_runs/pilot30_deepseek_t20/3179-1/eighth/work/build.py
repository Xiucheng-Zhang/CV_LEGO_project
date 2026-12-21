from brickagent import Assembly, UP, ID, spin


def build():
    model = Assembly("repair truck")

    # The original's 6x10 chassis, turned so the truck runs front-to-back.
    chassis = model.add(
        "3033", color="dark bluish grey", pose=spin(UP, 90)
    )

    # Four wheel-pin plates and their light-gray rims, set symmetrically.
    mounts = [
        ((30, 8, -70), ID, 0),
        ((-30, 8, -70), spin(UP, 180), 1),
        ((30, 8, 70), ID, 0),
        ((-30, 8, 70), spin(UP, 180), 1),
    ]
    for xyz, orient, stud in mounts:
        holder = model.attach(
            "4488",
            to=chassis.hole.near(xyz),
            by=("stud", stud),
            orient=orient,
            color="black",
        )
        model.attach(
            "6014a",
            to=holder.hinge[0],
            by=("hinge", 0),
            color="light bluish grey",
        )

    # Broad curved yellow hood at the front.
    hood = model.attach(
        "52031",
        to=chassis.stud.near((-50, 0, -70)),
        by=("hole", 5),
        orient=ID,
        color="yellow",
    )

    # Tall transparent windscreen rising from the hood.
    windscreen = model.attach(
        "4176",
        to=hood.stud.near((-10, -16, -50)),
        by=("hole", 3),
        orient=ID,
        color="trans brown",
    )

    # Yellow cab roof across the top of the windscreen.
    model.attach(
        "3795",
        to=windscreen.open[2],
        by=("hole", 4),
        orient=ID,
        color="yellow",
    )

    # White crane basket overhanging the rear of the bed.
    model.attach(
        "51858",
        to=chassis.stud.near((10, 0, 90)),
        by=("hole", 3),
        orient=ID,
        color="white",
    )

    return model
