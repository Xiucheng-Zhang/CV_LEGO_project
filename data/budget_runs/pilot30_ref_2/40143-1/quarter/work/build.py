"""A compact, three-storey Bricktober bakery, using 52 original pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Bricktober bakery — compact')

    def put(stem, color, x, y, z, turn=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The original eight-stud square site. The long lawn ties the two halves.
    put('3035', 'black', -20, 8, 10, 90)
    put('3035', 'black', 60, 8, 10, 90)
    lawn = put('3460', 'green', 20, 0, -60)

    # Ground floor: masonry back, green corners and a glazed shop entrance.
    for x in (-40, 20, 80):
        put('98283', 'sand green', x, -16, 60, 180)
    for x in (-50, 90):
        put('3005', 'sand green', x, -16, 20)
    put('3065', 'trans clear', 0, -16, 20)

    # Broad plates replace the numerous small floor and window pieces.
    for y in (-24, -88):
        put('3034', 'white', 20, y, 30)
        for x in (-20, 60):
            put('3710', 'white', x, y, 60)

    for y in (-48, -80):
        for x in (-40, 20, 80):
            put('4216', 'sand blue', x, y, 60, 180)
        for x in (-50, 50, 90):
            put('4216', 'sand blue', x, y, 30, 90)

    # Continuous white cornice, leaving the windows as open bays.
    put('4510', 'white', 20, -56, 20)
    put('3666', 'white', 20, -56, 60)
    for x in (-50, 90):
        put('3023b', 'white', x, -56, 50, 90)

    # A continuous shallow pitched roof and a lower rear roof edge.
    for x in (-20, 60):
        put('3020', 'dark tan', x, -96, 30)
    for z in (20, 40, 60):
        y = -96 if z != 60 else -88
        for x in (-40, 0, 40, 80):
            turn = 0 if z == 20 else 180
            put('85984', 'black', x, y, z, turn)

    # The bakery's large croissant sign, mounted on two genuine side studs.
    sign = put('11211', 'tan', 0, -48, 20)
    board = model.attach('15573', color='dark bluish grey',
                         to=sign.open[0], by=('hole', 0),
                         orient=spin((1, 0, 0), 90))
    model.attach('33125', color='dark orange', to=board.open[0],
                 by=('hole', 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90))

    # Sidewalk café umbrella, a red stool, and a small evergreen.
    pole = model.attach('64644', color='tan',
                        to=lawn.stud.near((-30, 0, -60)),
                        by=('tube', 0), orient=ID)
    model.attach('4740', color='dark tan', to=pole.open[0],
                 by=('tube', 0), orient=ID)
    model.attach('98138', color='dark red',
                 to=lawn.stud.near((-50, 0, -60)), by=('tube', 0), orient=ID)
    model.attach('59900', color='green',
                 to=lawn.stud.near((50, 0, -60)), by=('tube', 0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
