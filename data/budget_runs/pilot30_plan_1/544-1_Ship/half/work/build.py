"""A 55-piece cargo ship retaining the original's principal features."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    ship = Assembly("compact_cargo_ship")
    quarter = spin(UP, 90)

    def put(stem, color, x, y, z=0, turn=False):
        return ship.add(stem, color=color,
                        pose=move(x, y, z) @ (quarter if turn else ID))

    # Yellow hull: staggered red members above bind the seams.
    for z in (-20, 20):
        for x in (-160, -80, 0, 80):
            put("3001", "yellow", x, 0, z)
        put("3002", "yellow", 150, 0, z)
    for z in (-30, 30):
        put("3008", "red", -120, -24, z)
        put("3009", "red", 20, -24, z)
    for z in (-20, 20):
        put("3001", "red", 120, -24, z)
    put("3010", "red", 170, -24, turn=True)

    # Elevated blue plinth lets the black machinery's wheels clear the deck.
    put("3002", "red", -190, -24)
    put("3001", "blue", -200, -48)
    for x in (-220, -180):
        put("3137c05", "black", x, -72, turn=True)

    # Three low cargo hatches: the middle hatch is twice as long.
    for x, stem in ((-140, "3300"), (-60, "3299"), (20, "3300")):
        support = put("3003", "blue", x + (20 if stem == "3299" else 0), -24)
        ship.attach(stem, to=support.stud[0],
                    by=("hole", 4 if stem == "3299" else 0),
                    orient=ID, color="red")

    # White deckhouse, open framed sides and solid aft wall.
    ship.add("3853", color="white", pose=move(50, -96, 0) @ spin(UP, -90))
    put("3853", "white", 100, -96, -30)
    ship.add("3853", color="white", pose=move(100, -96, 30) @ spin(UP, 180))
    for y in (-48, -72):
        put("3001", "white", 160, y, turn=True)
    for z in (-20, 20):
        put("3003", "white", 160, -96, z)
        put("3034", "red", 100, -104, z)

    # A compact glazed bridge and solid red roof.
    for z in (-20, 20):
        put("3004", "trans clear", 50, -128, z, turn=True)
        put("3004", "red", 110, -128, z, turn=True)
    for z in (-30, 30):
        put("3004", "trans clear", 80, -128, z)
    for z in (-20, 20):
        put("3001", "red", 80, -152, z)
    put("3005", "blue", 50, -176, -30)

    # Tall yellow mast, transverse crossarm, and two red navigation tips.
    for y in (-96, -120, -144, -168, -192):
        put("3004", "yellow", -190, y, turn=True)
    put("3010", "yellow", -190, -216, turn=True)
    for z in (-30, 30):
        put("3005", "red", -190, -240, z)
    for y in (-240, -264):
        put("3004", "yellow", -190, y, turn=True)
    return ship


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
