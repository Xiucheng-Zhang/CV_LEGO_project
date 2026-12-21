from brickagent import Assembly, UP, ID, spin


def build():
    model = Assembly("police buggy")

    # Chassis: a long black spine with blue front and black rear wheel decks.
    spine = model.add("3034", pose=spin(UP, 90), color="black")
    front_deck = model.attach(
        "3032", to=spine.stud.near((10, 0, -70)),
        by=("hole", 21), orient=spin(UP, 90), color="blue",
    )
    rear_deck = model.attach(
        "3032", to=spine.stud.near((10, 0, 70)),
        by=("hole", 1), orient=spin(UP, 90), color="black",
    )

    # Four wheels. Mirror the same deck holes so the wheelbase is symmetric.
    for side in (1, -1):
        for deck in (front_deck, rear_deck):
            hole = deck.hole[8 if side > 0 else 15]
            hub = model.attach(
                "3700", to=hole, by=("open", 0),
                orient=spin(UP, 90 * side), color="black",
            )
            pin = model.attach(
                "3673", to=hub.socket[0], by=("pin", 0),
                flip=True, slide=10, color="light grey",
            )
            model.attach(
                "2515a", to=pin.pin[1], by=("socket", 0),
                slide=-14, color="black",
            )

    # Blue front body topped by the large trans-red canopy.
    hood = model.attach(
        "3001", to=front_deck.stud.near((10, -8, -110)),
        by=("hole", 0), orient=spin(UP, 90), color="blue",
    )
    lift = model.attach(
        "3023b", to=hood.stud.near((0, hood.pose.t[1], -110)),
        by=("hole", 0), orient=spin(UP, 90), color="blue",
    )
    riser = model.attach(
        "3004", to=lift.stud.near((0, lift.pose.t[1], -110)),
        by=("hole", 0), orient=spin(UP, 90), color="blue",
    )
    hinge_plate = model.attach(
        "4315", to=riser.stud.near((0, riser.pose.t[1], -110)),
        by=("hole", 2), orient=ID, color="black",
    )
    model.attach(
        "2507", to=hinge_plate.hinge[0], by=("hinge", 0), color="trans red",
    )

    # Rear blue cabin with a trans-red rear window.
    support = model.attach(
        "3024", to=rear_deck.stud.near((30, -8, 90)),
        by=("hole", 0), orient=spin(UP, 90), color="black",
    )
    cabin = model.attach(
        "4857", to=support.stud[0], by=("hole", 8),
        orient=spin(UP, 90), color="blue",
    )
    window = model.attach(
        "4033", to=rear_deck.stud.near((-30, -8, 170)),
        by=("hole", 0), orient=ID, color="blue",
    )
    model.attach(
        "3855b", to=window.hinge[0], by=("hinge", 0), color="trans red",
    )

    # POLICE panels stand on the cabin roof, printed faces outward.
    for side, panel_part in ((1, "2362ap54"), (-1, "2362ap53")):
        stud = cabin.stud.near((10 * side, -40, 110))
        hole_index = 1 if side > 0 else 0
        model.attach(
            panel_part, to=stud, by=("hole", hole_index),
            orient=spin(UP, -90 * side), color="black",
        )

    # Twin red antennas and marker lights.
    for x in (-10, 10):
        model.attach(
            "3957a", to=cabin.stud.near((x, -40, 150)),
            by=("tube", 0), color="trans red",
        )
    for x in (-30, 30):
        model.attach(
            "6141", to=window.open.near((x, -80, 170)),
            by=("tube", 0), color="trans red",
        )

    return model


if __name__ == "__main__":
    from brickagent import check, clashes, connections, parts, view

    model = build()
    check(model)
    print(f"pieces: {len(parts(model))}")
    print(f"clashes: {len(clashes(model))}")
    print(f"components: {len(connections(model).components)}")
    view(model, "render.png")
