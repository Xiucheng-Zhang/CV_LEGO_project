"""A 32-piece Super Soarer, retaining the wing planform and cockpit."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly("Super Soarer - 32 pieces")

    def add(part, color, xyz, angle=0):
        return model.add(part, color=color,
                         pose=move(*xyz) @ spin(UP, angle))

    # Nose shell and the spine beneath the canopy.
    add("3034", "light bluish grey", (0, 0, 10), 90)
    add("41767", "yellow", (-20, -24, -30))
    add("41768", "yellow", (20, -24, -30))
    add("3034", "black", (0, -32, 50), 90)
    bracket = add("44728", "white", (0, -32, -60))
    # The sideways cone seats on all four studs of the nose bracket.
    model.attach("3942b", to=bracket.open[0], by=("hole", 0),
                 orient=spin((1, 0, 0), 90), color="black")
    add("30602", "trans brown", (0, -32, -10))
    add("30602", "trans brown", (0, -32, 30), 180)

    # A transverse spar joins the large wing plates and the fuselage spine.
    add("3034", "light bluish grey", (0, -24, 130))
    add("3832", "yellow", (0, -40, 210), 90)
    for side in (-1, 1):
        add("3832", "yellow", (side * 100, -32, 150))
        add("50305" if side < 0 else "50304", "yellow",
            (side * 120, -32, 100), -90 if side < 0 else 90)
        add("41769" if side < 0 else "41770", "dark blue",
            (side * 40, -40, 110))
        add("4162", "dark blue", (side * 100, -40, 160))
        add("43722" if side < 0 else "43723", "white",
            (side * 200, -40, 140))

    # White dorsal stripe and the small, swept horizontal tail.
    for x in (-10, 10):
        add("4162", "white", (x, -48, 170), 90)
    add("2419", "yellow", (0, -32, 280))
    for side in (-1, 1):
        add("41770" if side < 0 else "41769", "yellow",
            (side * 60, -40, 270), -90 if side < 0 else 90)
        add("3660b", "light bluish grey", (side * 60, -16, 140))

    # Three slopes form the swept vertical stabilizer, with a red beacon.
    add("3040b", "yellow", (-10, -64, 280))
    add("3665b", "yellow", (-10, -64, 300), 180)
    add("3040b", "yellow", (-10, -88, 300))
    add("3005", "yellow", (-10, -88, 320))
    add("54200", "trans red", (-10, -88, 300))
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
