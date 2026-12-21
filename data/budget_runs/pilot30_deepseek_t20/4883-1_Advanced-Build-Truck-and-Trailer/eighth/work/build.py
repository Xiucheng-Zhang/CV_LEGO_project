from brickagent import Assembly, ID, UP, check, move, spin


def build():
    """Compact truck and trailer: 26-piece stand-in for the 202-piece original."""
    model = Assembly("compact truck and trailer")

    tractor = model.add("3035", color="black", pose=move(-170, 0, 0))
    trailer = model.add("3029", color="black", pose=move(70, 0, 0))

    # Hitch plate bridges the tractor frame and the trailer deck.
    model.attach(
        "3460",
        to=tractor.stud.near((-100, 0, -10)),
        by=("hole", 1),
        orient=ID,
        color="red",
    )

    # Cab-over body, windscreen and full-width roof.
    cab = model.attach(
        "3032",
        to=tractor.stud.near((-240, 0, -30)),
        by=("hole", 0),
        orient=ID,
        color="red",
    )
    # Front hood wall and the pillar that carries the windscreen.
    model.attach(
        "3010",
        to=cab.stud.near((-220, -8, 0)),
        by=("hole", 1),
        orient=spin(UP, 90),
        color="red",
    )
    pillar = model.attach(
        "3010",
        to=cab.stud.near((-190, -8, 0)),
        by=("hole", 1),
        orient=spin(UP, 90),
        color="red",
    )
    windscreen = model.attach(
        "4176",
        to=pillar.stud.near((-190, -32, 0)),
        by=("hole", 2),
        orient=spin(UP, 90),
        color="trans brown",
    )
    model.attach(
        "3032",
        to=windscreen.open.near((-190, -88, 0)),
        by=("hole", 0),
        orient=spin(UP, 90),
        color="red",
    )

    # Flat red rack over the trailer deck and a rear tail bumper.
    model.attach(
        "3032",
        to=trailer.stud.near((100, 0, -10)),
        by=("hole", 9),
        orient=ID,
        color="red",
    )
    model.attach(
        "3010",
        to=trailer.stud.near((180, 0, -10)),
        by=("hole", 1),
        orient=spin(UP, 90),
        color="red",
    )

    # Side-facing wheel brackets carrying spacers, silver rims and tyres.
    def wheel(base, x, left):
        ang = ID if left else spin(UP, 180)
        zo = -30 if left else 30
        zf = -44 if left else 44
        bracket = model.attach(
            "2436a",
            to=base.hole.near((x, 8, zo)),
            by=("stud", 0),
            orient=ang,
            color="red",
        )
        spacer = model.attach(
            "6141",
            to=bracket.open.near((x, 18, zf)),
            by=("tube", 0),
            color="trans clear",
        )
        rim = model.attach(
            "51377",
            to=spacer.stud[0],
            by=("hole", 0),
            color="metallic silver",
        )
        model.attach("30391", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    wheel(tractor, -240, True)
    wheel(tractor, -250, False)
    wheel(trailer, 150, True)
    wheel(trailer, 140, False)

    return model


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd", check=True)
    from brickagent import view

    view(m, "render.png")
