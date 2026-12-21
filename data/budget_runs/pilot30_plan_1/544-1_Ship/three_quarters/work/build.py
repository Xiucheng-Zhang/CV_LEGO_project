"""An 82-piece cargo ship, preserving the original's principal features."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly("reduced_ship")

    def put(part, color, x, y, z=0, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # A central keel support. Long side bands are tied by the deck above.
    put("3001", "blue", -20, 0)
    for z in (-20, 20):
        for x in (-100, -20, 60, 140):
            put("3001", "yellow", x, -24, z)
        for x in (-170, -230):
            put("3002", "yellow", x, -24, z)
        put("3003", "yellow", 200, -24, z)
    put("3004", "yellow", -270, -24, turn=90)

    # Red sheer line and the broad aft deck.
    for z in (-20, 20):
        put("3001", "red", 160, -48, z)
    for x in (-270, -210):
        put("3002", "red", x, -48)
    for x in (100, 220):
        put("3001", "red", x, -48, turn=90)
    for z in (-30, 30):
        put("3008", "red", -200, -48, z)
        put("3009", "red", -60, -48, z)
        put("3010", "red", 40, -48, z)

    # Three pitched cargo covers, with one full-width support each.
    for x in (-120, 40):
        put("3003", "blue", x, -48)
        put("3300", "red", x, -72)
    put("3001", "blue", -40, -48)
    put("3299", "red", -40, -72)

    # Projecting bow, low blue rails, and yellow machinery platform.
    for z in (-10, 10):
        put("3010", "blue", -300, -72, z)
    for z in (-30, 30):
        put("3010", "blue", -180, -72, z)
    put("3001", "blue", -240, -72, turn=90)
    put("3010", "yellow", -190, -96, turn=90)
    for z in (-10, 10):
        put("3010", "yellow", -240, -96, z)
    for x in (-260, -220):
        put("3137c05", "black", x, -120, turn=90)

    # Yellow mast with paired red lights on its crossarm.
    for y in (-144, -168, -192):
        put("3004", "yellow", -210, y, turn=90)
    put("3010", "yellow", -210, -216, turn=90)
    for z in (-10, 10):
        put("3005", "yellow", -210, -240, z)
    for z in (-30, 30):
        put("3005", "red", -210, -240, z)
    for y in (-264, -288):
        put("3004", "yellow", -210, y, turn=90)

    # Tall white cabin: solid stern, paneled front, two open side frames.
    for y in (-72, -96):
        put("3001", "white", 200, y, turn=90)
    for z in (-20, 20):
        put("3003", "white", 200, -120, z)
    put("3853", "white", 90, -120, turn=-90)
    put("3853", "white", 140, -120, -30)
    put("3853", "white", 140, -120, 30, turn=180)
    put("3854", "white", 86, -116, 34)
    put("3854", "white", 86, -116, -34, turn=180)
    for z in (-20, 20):
        put("3034", "red", 140, -128, z)

    # Wheelhouse sides support its window band and overhanging roof.
    put("3010", "red", 170, -152, turn=90)
    for z in (-30, 30):
        put("3010", "red", 120, -152, z)
        put("3004", "red", 160, -176, z)
        put("3004", "trans clear", 120, -176, z)
    put("3004", "trans clear", 170, -176, turn=90)
    for z in (-20, 20):
        put("3004", "trans clear", 90, -176, z, turn=90)
        put("3020", "red", 160, -184, z)
        put("3021", "red", 90, -184, z)

    # Short corner chimney and red roof beacon.
    put("3005", "red", 210, -152, 30)
    put("3005", "blue", 210, -176, 30)
    put("3003", "red", 120, -208)
    return model


if __name__ == "__main__":
    from brickagent import check
    ship = build()
    check(ship)
    ship.write("model.mpd")
