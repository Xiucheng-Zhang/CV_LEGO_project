"""A compact Bricktober pizzeria, rebuilt from 27 of the original pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("Little pizza place")

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The original street footprint, with a paved outdoor table area.
    base = put("3036", "black", -20, 0, -10, 90)
    paving = put("3795", "light bluish grey", -20, -8, -70)

    # Three courses of masonry. Staggered side walls leave window openings.
    for y in (-24, -48):
        put("15533", "medium nougat", -20, y, 60, 180)
    for y, z in ((-24, 10), (-48, 30), (-72, 30)):
        put("98283", "medium nougat", -50, y, z, 90)
        put("98283", "medium nougat", 10, y, z, 90)
    for x in (-40, 0):
        put("98283", "medium nougat", x, -72, 60, 180)

    # The upper facade is tied to the side walls by the roof plates.
    for x in (-50, 10):
        put("3005", "medium nougat", x, -72, 0)
    sign = put("11211", "red", -20, -72, 0)
    model.attach("4150p02", to=sign.open[0], by=("hole", 1),
                 orient=spin((1, 0, 0), 90), color="yellow")

    for z in (10, 50):
        put("3795", "light bluish grey", -20, -80, z)

    # A continuous lintel carries the four Italian-colored awning strips.
    lintel = put("3710", "red", -20, -32, 0)
    for i, color in enumerate(("green", "white", "red", "green")):
        model.attach("11477", to=lintel.stud[i], by=("hole", 0),
                     orient=ID, color=color)

    pole = model.attach("64644", to=paving.stud.near((-50, -8, -80)),
                        by=("tube", 0), orient=ID, color="black")
    model.attach("4740", to=pole.open[0], by=("tube", 0),
                 orient=ID, color="red")
    for z in (-40, -20):
        put("3666", "light bluish grey", -20, -8, z)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
