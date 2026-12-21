"""A 32-piece Super Soarer, using only the original set's inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("Super Soarer - 32 pieces")

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # A transverse spar binds both halves of the broad, swept main wing.
    put("3034", "light bluish grey", 0, 0, 130)
    for side in (-1, 1):
        put("3832", "yellow", side * 100, -8, 150)
        put("50304" if side == 1 else "50305", "yellow",
            side * 120, -8, 100, side * 90)
        put("4162", "dark blue", side * 100, -16, 160)
        put("43723" if side == 1 else "43722", "white",
            side * 200, -16, 140)
        # The nacelles also make a broad, flat landing footprint.
        put("3660b", "light bluish grey", side * 60, 8, 140)

    # Overlapping longitudinal plates tie the cockpit, wings and tail together.
    put("3034", "black", 0, -8, 50, 90)
    put("3832", "yellow", 0, -16, 190, 90)
    for x in (-10, 10):
        put("4162", "white", x, -24, 170, 90)

    # Tapered yellow nose, smoked canopy and the original black nose cone.
    put("41767", "yellow", -20, 0, -10)
    put("41768", "yellow", 20, 0, -10)
    nose = put("44728", "white", 0, -8, -40)
    model.attach("3942b", color="black", to=nose.open[0],
                 by=("hole", 1), orient=spin((1, 0, 0), 90))
    put("30602", "trans brown", 0, -8, 10)
    put("30602", "trans brown", 0, -8, 50, 180)

    # Short swept stabilizers repeat the main wing's yellow / blue pattern.
    put("2419", "yellow", 0, -8, 280)
    put("41769", "yellow", 60, -16, 270, 90)
    put("41770", "yellow", -60, -16, 270, -90)
    put("2431", "dark blue", 60, -16, 300)
    put("2431", "dark blue", -60, -16, 300)

    # A centered, swept vertical fin with the two red navigation-light slopes.
    pedestal = put("3794b", "white", 0, -24, 280)
    lower = model.attach("3622", color="yellow", to=pedestal.open[0],
                         by=("hole", 1), orient=spin(UP, 90))
    top = model.attach("3040b", color="yellow", to=lower.stud[1],
                       by=("hole", 1), orient=ID)
    rear = model.attach("3005", color="yellow", to=lower.stud[2],
                        by=("hole", 0), orient=ID)
    model.attach("54200", color="trans red", to=top.stud[0],
                 by=("hole", 0), orient=ID)
    model.attach("54200", color="trans red", to=rear.stud[0],
                 by=("hole", 0), orient=spin(UP, 180))
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
