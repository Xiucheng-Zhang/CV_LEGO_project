"""A thirteen-piece silhouette of the yellow repair truck."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("compact_repair_truck")
    lengthwise = spin(UP, 90)
    chassis = model.add("3033", pose=lengthwise, color="dark bluish grey")

    arches = {}
    for side in (-1, 1):
        rotation = spin(UP, 90 * side)
        for z in (-80, 80):
            # Seat the inner mounting row on the chassis.
            arch = model.attach(
                "50745", to=chassis.stud.near((side * 30, 0, z - side * 10)),
                by=("hole", 0), orient=rotation, color="dark bluish grey",
            )
            arches[side, z] = arch

    bonnet = model.attach(
        "3010", to=arches[1, -80].stud.near((30, -24, -90)),
        by=("hole", 3), orient=ID, color="yellow",
    )
    windscreen = model.attach(
        "4176", to=bonnet.stud.near((-30, -48, -90)),
        by=("hole", 2), orient=ID, color="trans brown",
    )
    roof = model.attach(
        "52031", to=windscreen.open[1], by=("hole", 7),
        orient=ID, color="yellow",
    )
    for hole in (6, 13):
        model.attach(
            "3245a", to=roof.hole[hole], by=("stud", 0),
            orient=lengthwise, color="yellow",
        )

    locker = model.attach(
        "4532", to=chassis.stud.near((10, 0, 30)), by=("hole", 0),
        orient=lengthwise, color="light bluish grey",
    )
    boom = model.attach(
        "30388", to=locker.stud[0], by=("hole", 0),
        orient=lengthwise, color="light bluish grey",
    )
    model.attach(
        "51858", to=boom.hinge[0], by=("hinge", 0),
        orient=spin(UP, 180), color="white",
    )
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
