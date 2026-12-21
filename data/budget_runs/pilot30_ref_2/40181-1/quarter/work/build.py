"""A 27-piece interpretation of the Bricktober pizza restaurant."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("Pizza restaurant")

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    base = put("3036", "black", -20, 0, -10, 90)
    # Ground-floor storefront and masonry piers surround an open interior.
    for x in (-70, -30):
        put("3005", "trans clear", x, -24, 0)
    # A broad pavement plate replaces the small patio tiles.
    put("3795", "light bluish grey", -20, -8, -50)
    for x in (-70, 30):
        put("98283", "medium nougat", x, -24, 30, 90)
    for x in (-60, 20):
        put("98283", "medium nougat", x, -24, 60)

    front = put("15533", "medium nougat", -40, -48, 0)
    put("15533", "medium nougat", -20, -48, 60)
    for x in (-70, 30):
        put("98283", "medium nougat", x, -48, 30, 90)

    put("3795", "light bluish grey", -20, -56, 30)
    # Curved Italian-flag awning attached to the storefront wall.
    for x, shade in zip((-70, -50, -30, -10),
                        ("green", "white", "red", "green")):
        model.attach("11477", color=shade,
                     to=front.stud.near((x, -48, 0)),
                     by=("hole", 0), orient=ID)

    sign = put("11211", "red", -40, -80, 20)
    model.attach("4150p02", color="yellow", to=sign.open[0],
                 by=("hole", 0), orient=spin((1, 0, 0), 90))
    for x in (-70, 30):
        put("98283", "medium nougat", x, -80, 30, 90)
    for x in (-60, 20):
        put("98283", "medium nougat", x, -72, 60)
    put("3795", "light bluish grey", -20, -88, 30)
    put("3666", "light bluish grey", -20, -80, 60)

    parasol = model.attach("64644", color="black",
                           to=base.stud.near((-50, 0, -80)),
                           by=("tube", 0), orient=ID)
    model.attach("4740", color="red", to=parasol.open[0],
                 by=("tube", 0), orient=ID)
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
