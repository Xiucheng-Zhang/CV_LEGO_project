"""A 26-piece red cab-over tractor and low trailer."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("red_truck_and_trailer")
    lengthwise = spin(UP, 90)

    tractor = model.add("3035", color="black", pose=lengthwise)
    # The narrow spine overlaps both decks, leaving a visible coupling gap.
    spine = model.attach(
        "2445", to=tractor.stud.near((-10, 0, -10)),
        by=("hole", 1), orient=lengthwise, color="black",
    )
    trailer = model.attach(
        "3029", to=spine.hole.near((-10, 0, 130)),
        by=("stud", 2), orient=lengthwise, color="black",
    )

    for deck, z in ((tractor, -40), (tractor, 60), (trailer, 300)):
        axle = model.attach(
            "6249", to=deck.hole.near((-30, 8, z - 10)),
            by=("stud", 0), orient=ID, color="dark bluish grey",
        )
        for side, angle in ((0, -90), (1, 90)):
            rim = model.attach(
                "51377", to=axle.pin[side], by=("socket", 0),
                orient=spin(UP, angle), color="metallic silver",
            )
            model.attach(
                "30648", to=rim.fixed[0], by=("fixed", 0),
                color="rubber black",
            )

    # Broad curved red lower body: two halves fill the cab's footprint.
    lower = []
    for x in (-30, 10):
        lower.append(model.attach(
            "6215", to=tractor.stud.near((x, 0, -30)),
            by=("hole", 0), orient=spin(UP, -90), color="red",
        ))
    waist = model.attach(
        "3032", to=lower[0].stud[0], by=("hole", 6),
        orient=ID, color="red",
    )
    glass = model.attach(
        "4176", to=waist.stud[0], by=("hole", 0),
        orient=ID, color="trans brown",
    )
    roof = model.attach(
        "3032", to=glass.open[0], by=("hole", 1),
        orient=ID, color="red",
    )
    model.attach(
        "45677", to=roof.stud.near((-10, -88, -70)),
        by=("hole", 5), orient=ID, color="red",
    )

    for x in (-30, 30):
        model.attach(
            "3010", to=trailer.stud.near((x, 0, 150)),
            by=("hole", 0), orient=lengthwise, color="red",
        )
    return model


if __name__ == "__main__":
    from brickagent import check
    result = build()
    check(result)
    result.write("model.mpd")
