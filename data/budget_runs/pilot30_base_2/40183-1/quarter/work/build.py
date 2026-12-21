"""A compact, 38-piece interpretation of the Bricktober town hall."""
from brickagent import Assembly, ID, UP, move, spin, check


def build():
    model = Assembly('Compact town hall')

    def put(stem, color, x, y, z, turn=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The original six-by-eight plaza, with a narrower four-stud building.
    base = put('3036', 'black', 0, 0, 0, 90)
    for x in (-30, 30):
        put('3622', 'light bluish grey', x, -24, 30, 90)
    for x in (-20, 20):
        put('3021', 'tan', x, -32, 30, 90)

    # Two stories, transparent front windows and continuous white cornices.
    for y in (-56, -88):
        for x in (-30, 30):
            put('3004', 'tan', x, y, 20, 90)
        put('3065', 'trans clear', 0, y, 10)
        if y == -56:
            put('3003', 'tan', 0, y, 40)
        else:
            for x in (-10, 10):
                put('3005', 'tan', x, y, 50)
        for x in (-20, 20):
            put('3021', 'white', x, y - 8, 30, 90)

    # Copper-green roof shoulders frame the narrow central clock tower.
    for x, turn in ((-30, -90), (30, 90)):
        for z in (10, 30):
            put('54200', 'sand green', x, -96, z, turn)
    put('3003', 'tan', 0, -120, 20)
    holder = put('11211', 'tan', 0, -144, 10)
    for x in (-10, 10):
        put('3005', 'tan', x, -144, 30)
    put('3022', 'tan', 0, -152, 20)
    put('30367b', 'light bluish grey', 0, -176, 20)
    clock_rotation = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    model.attach('4150p03', color='white', to=holder.open[0],
                 by=('hole', 0), orient=clock_rotation)

    # The spindled fence becomes the four columns of the projecting entrance.
    put('3021', 'tan', 0, -8, -10, 90)
    put('15332', 'white', 0, -56, -30)
    for x in (-20, 20):
        put('32028', 'white', x, -64, -30)
        put('54200', 'sand green', x - (10 if x < 0 else -10),
            -64, -30, -90 if x < 0 else 90)

    # Street furniture and one red flower retain the plaza's small accents.
    model.attach('64644', color='black',
                        to=base.stud.near((-50, 0, -50)),
                        by=('tube', 0), orient=ID)
    flower = put('33291', 'bright green', 50, -8, -10)
    model.attach('6141', color='red', to=flower.open[0],
                 by=('tube', 0), orient=ID)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
