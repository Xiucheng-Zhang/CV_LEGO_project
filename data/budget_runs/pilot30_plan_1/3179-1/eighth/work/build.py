"""Thirteen-piece utility truck retaining the cab, wheels, boom and basket."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("compact_bucket_truck")
    quarter = spin(UP, 90)
    reverse = spin(UP, 180)
    deck = model.add("3033", color="dark bluish grey", pose=quarter)

    # Each original wheel carrier sits directly beneath the shared deck.
    for z in (-60, 60):
        for side in (-1, 1):
            orient = ID if side == 1 else reverse
            mount = model.attach(
                "4488", to=deck.hole.near((side * 50, 8, z - side * 10)),
                by=("stud", 2), orient=orient, color="black",
            )
            model.attach("6014a", to=mount.hinge[0], by=("hinge", 0),
                         color="light bluish grey")

    windshield = model.attach(
        "4176", to=deck.stud.near((-50, 0, -90)), by=("hole", 0),
        orient=ID, color="trans brown",
    )
    model.attach("52031", to=windshield.open[1], by=("hole", 7),
                 orient=ID, color="yellow")

    boom = model.attach(
        "30388", to=deck.stud.near((10, 0, -10)), by=("hole", 0),
        orient=quarter, color="light bluish grey",
    )
    model.attach("51858", to=boom.hinge[0], by=("hinge", 0),
                 orient=reverse, color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    truck = build()
    check(truck)
    truck.write("model.mpd")
