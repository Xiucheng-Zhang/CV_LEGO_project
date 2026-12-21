"""A compact three-axle interpretation of the red truck and flatbed trailer."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("red_truck_and_trailer")
    quarter = spin(UP, 90)
    half = spin(UP, 180)

    # Red tractor frame, with a narrow overlapping drawbar and trailer deck.
    frame = model.add("3032", pose=quarter, color="red")
    drawbar = model.attach("2445", to=frame.stud.near((-10, 0, 50)),
                           by=("hole", 1), orient=quarter, color="black")
    # The drawbar overlaps both the tractor frame and the broad trailer deck.
    deck = model.attach("3029", to=drawbar.hole.near((10, 0, 190)),
                        by=("stud", 1), orient=quarter, color="black")

    # Each axle is a pin brick, two silver rims, and two treaded tyres.
    for z in (-40, 120, 360):
        support = frame if z < 0 else drawbar if z < 200 else deck
        axle = model.attach("6249", to=support.hole.near((-10 if z == 120 else -30,
                                                 0 if z == 120 else 8, z - 10)),
                            by=("stud", 2 if z == 120 else 0), orient=ID,
                            color="dark bluish grey")
        for side, pin_index in ((-1, 0), (1, 1)):
            rim = model.attach("51377", to=axle.pin[pin_index],
                               by=("socket", 0), orient=spin(UP, side * 90),
                               color="metallic silver")
            model.attach("30391" if z == 120 else "30648", to=rim.fixed[0], by=("fixed", 0),
                         color="rubber black")

    # Stacked bricks give the cab its tall, red front.
    lower = model.attach("3010", to=frame.stud.near((-10, 0, -50)),
                         by=("hole", 1), orient=ID, color="red")
    upper = model.attach("3010", to=lower.stud[0], by=("hole", 0),
                         orient=ID, color="red")
    windscreen = model.attach("4176", to=upper.stud[2],
                             by=("hole", 4), orient=ID, color="trans brown")
    roof = model.attach("3032", to=windscreen.open[0],
                        by=("hole", 0), orient=ID, color="red")
    # A single curved fairing frees pieces for the broad red rear cab wall.
    model.attach("45677", to=roof.stud.near((-30, -104, -10)),
                 by=("hole", 2), orient=ID, color="red")
    back_bracket = model.attach("2436a", to=roof.hole.near((-10, -96, 30)),
                                by=("stud", 1), orient=half, color="red")
    model.attach("3032", to=back_bracket.open[1], by=("hole", 12),
                 orient=spin((1, 0, 0), -90), color="red")
    model.attach("3010", to=drawbar.stud.near((-10, -8, 190)),
                 by=("hole", 1), orient=ID, color="red")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
