from brickagent import Assembly, ID, UP, spin, move


def build():
    model = Assembly("rover")

    right = model.add("3895", pose=move(70, 0, 0) @ spin(UP, 90), color="black")
    left = model.add("3895", pose=move(-70, 0, 0) @ spin(UP, -90), color="black")

    # Black chassis plate bridges the two rails; the blue deck sits centred above it.
    base = model.attach(
        "3035",
        to=right.open.near((70, 0, 30)),
        by=("hole", 31),
        orient=ID,
        color="black",
    )
    deck = model.attach(
        "3036",
        to=base.stud.near((10, -8, 30)),
        by=("hole", 32),
        orient=spin(UP, 90),
        color="blue",
    )

    # Two axles per side.  The outboard slide keeps the rim clear of the pin head.
    for rail, x in ((right, 70), (left, -70)):
        for z in (-60, 60):
            pin = model.attach(
                "3749",
                to=rail.socket.near((x, 10, z)),
                by=("pin", 0),
                color="light grey",
            )
            rim = model.attach(
                "3482",
                to=pin.axle[0],
                by=("cross", 0),
                slide=-5,
                color="light grey",
            )
            model.attach(
                "3483",
                to=rim.fixed[0],
                by=("fixed", 0),
                color="rubber black",
            )

    # Tall blue cabin.  Both window walls sit along Z on the rear half of the deck.
    walls = []
    for x in (-50, 50):
        wall = model.attach(
            "4033",
            to=deck.stud.near((x, -8, -10)),
            by=("hole", 1),
            orient=spin(UP, 90),
            color="blue",
        )
        walls.append(wall)

    # Front cabin wall just behind the canopy.
    model.attach(
        "4033",
        to=deck.stud.near((-10, -16, -30)),
        by=("hole", 1),
        orient=ID,
        color="blue",
    )

    # Studded trans-yellow roof, tied to the rear wall top.
    roof = model.attach(
        "3036",
        to=walls[0].open.near((-50, -80, -30)),
        by=("hole", 17),
        orient=spin(UP, 90),
        color="trans yellow",
    )

    # Transparent blue front canopy/hood.
    model.attach(
        "3939",
        to=deck.stud.near((50, -8, -50)),
        by=("hole", 9),
        orient=ID,
        color="trans dark blue",
    )

    return model


if __name__ == "__main__":
    from brickagent import check, parts

    model = build()
    print(check(model))
    for p in parts(model):
        print(p.stem, p.color, p.pos)
    model.write("model.mpd", check=True)
