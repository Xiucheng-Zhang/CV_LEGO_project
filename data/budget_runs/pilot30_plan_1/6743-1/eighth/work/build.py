"""A 21-piece green sports coupe, using only the original inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("compact_green_coupe")
    chassis = model.add(
        "3036", pose=spin(UP, 90), color="light bluish grey"
    )

    for side in (-1, 1):
        orientation = spin(UP, side * 90)
        for z in (-60, 60):
            mount = model.attach(
                "2458", to=chassis.hole.near((side * 50, 8, z - side * 10)),
                by=("stud", 0), orient=orientation, color="light bluish grey",
            )
            rim = model.attach(
                "55981", to=mount.pin[0], by=("socket", 0),
                orient=spin(UP, -side * 90), color="light bluish grey",
            )
            model.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    hood = model.attach(
        "3032", to=chassis.stud.near((-50, 0, -70)),
        by=("hole", 2), orient=ID, color="green",
    )
    for x in (-10, 10):
        model.attach(
            "50950", to=hood.stud.near((x, -8, -110)),
            by=("hole", 1), orient=ID, color="white",
        )
    windshield = model.attach(
        "58181", to=hood.stud.near((-50, -8, -50)),
        by=("hole", 0), orient=ID, color="trans clear",
    )
    roof = model.attach(
        "3034", to=windshield.stud[0], by=("hole", 2),
        orient=ID, color="green",
    )
    model.attach(
        "2431", to=roof.stud[4], by=("hole", 0), orient=ID, color="white",
    )
    wing_support = model.attach(
        "3004", to=chassis.stud.near((-10, 0, 70)),
        by=("hole", 0), orient=ID, color="green",
    )
    model.attach(
        "3034", to=wing_support.stud[0], by=("hole", 6), orient=ID, color="green",
    )
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
