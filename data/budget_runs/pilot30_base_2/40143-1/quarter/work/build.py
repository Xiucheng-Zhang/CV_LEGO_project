"""A 52-piece Bricktober bakery, retaining the two-storey facade and cafe."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Bricktober bakery - compact inventory')

    def put(part, color, x, y, z, angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Two original base plates, joined by the building above.
    for x in (-20, 60):
        put('3035', 'black', x, 0, 10, 90)

    # Ground-floor masonry, side windows, and glazed shop entrance.
    for x in (-40, 20, 80):
        put('98283', 'sand green', x, -24, 80, 180)
    for x in (-50, 90):
        put('32000', 'tan', x, -24, 50, 90)
    put('3065', 'trans clear', 0, -24, 20)

    # Lower cornice. The broad central plate ties the base halves together.
    put('3034', 'white', 20, -32, 50)
    for z in (20, 80):
        for x in (-20, 60):
            put('3710', 'white', x, -32, z)

    # The twelve grooved blue piers retain the original window rhythm.
    for y in (-56, -88):
        for x in (-40, 20, 80):
            put('4216', 'sand blue', x, y, 80, 180)
        for x, angle in ((-50, 90), (50, 90), (90, -90)):
            put('4216', 'sand blue', x, y, 30, angle)

    # Continuous middle-floor white trim, leaving open window apertures.
    for x in (-40, 0, 40, 80):
        put('32028', 'white', x, -64, 20)
    for x in (-50, 90):
        put('3623', 'white', x, -64, 60, 90)
    put('3666', 'white', 20, -64, 80)

    # Roof cornice; all pieces are connected through the blue columns.
    put('3034', 'white', 20, -96, 50)
    put('4510', 'white', 20, -96, 20)
    put('3710', 'white', -20, -96, 80)
    for x in (40, 80):
        put('3023b', 'white', x, -96, 80)

    # Two pitched black roof bays.
    for x, angle in ((-30, -90), (-10, 90), (50, -90), (70, 90)):
        for z in (30, 70):
            put('85984', 'black', x, -96, z, angle)

    # Bakery sign with its central stud carrying the original croissant.
    sign = put('11211', 'tan', 0, -56, 20)
    face = model.attach('15573', to=sign.open[0], by=('hole', 0),
                        orient=spin((1, 0, 0), 90), color='dark bluish grey')
    model.attach('33125', to=face.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='dark orange')

    # Front garden strip and the little outdoor umbrella.
    garden = put('3460', 'green', 20, -8, -60)
    pole = model.attach('64644', to=garden.stud[1], by=('tube', 0),
                        orient=ID, color='tan')
    model.attach('4740', to=pole.open[0], by=('tube', 0),
                 orient=ID, color='dark tan')
    model.attach('59900', to=garden.stud[5], by=('tube', 0),
                 orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
