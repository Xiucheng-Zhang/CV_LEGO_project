"""A reduced Bricktober bakery with two blue stories and its croissant sign."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Bricktober bakery — reduced')

    def put(part, color, x, y, z, yaw=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, yaw))

    # Two full-size paving slabs, tied together by the building and lawn.
    put('3035', 'black', -20, 8, 10, 90)
    put('3035', 'black', 60, 8, 10, 90)

    # Ground-floor masonry, with open shop windows between the piers.
    for x in (-40, 20, 80):
        put('98283', 'sand green', x, -16, 80, 180)
    for x in (-50, 90):
        put('32000', 'tan', x, -16, 50, 90)
        put('3005', 'sand green', x, -16, 20)
    door = put('3065', 'trans clear', 0, -16, 20)

    # First white cornice.
    put('3034', 'white', 20, -24, 50)
    put('3023b', 'white', -40, -24, 20)
    put('3710', 'white', 60, -24, 20)
    for x in (-20, 60):
        put('3710', 'white', x, -24, 80)

    for y in (-48, -80):
        for x in (-40, 20, 80):
            put('4216', 'sand blue', x, y, 80, 180)
        for x in (-50, 50, 90):
            put('4216', 'sand blue', x, y, 30, 90)

    # Continuous sills make the open spaces read as windows.
    for x in (-50, 90):
        put('3623', 'white', x, -56, 60, 90)
    put('3666', 'white', 20, -56, 80)
    for x in (-40, 40, 80):
        put('32028', 'white', x, -56, 20)

    put('3034', 'white', 20, -88, 50)
    put('4510', 'white', 20, -88, 20)
    for x in (-20, 60):
        put('3710', 'white', x, -88, 80)

    # Two broad, dark gables over the roof.
    for x in (-30, -10, 50, 70):
        yaw = -90 if x in (-30, 50) else 90
        for z in (30, 70):
            put('85984', 'black', x, -88, z, yaw)

    # The bakery's projecting croissant sign.
    sign = model.attach('11211', to=door.stud[0], by=('hole', 0), orient=ID, color='tan')
    backing = model.attach('15573', to=sign.open[0], by=('hole', 0),
                           orient=spin((1, 0, 0), 90), color='dark bluish grey')
    model.attach('33125', to=backing.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='dark orange')

    lawn = put('3460', 'green', 20, 0, -60)
    parasol = model.attach('64644', to=lawn.stud[1], by=('tube', 0), orient=ID, color='tan')
    model.attach('4740', to=parasol.open[0], by=('tube', 0), orient=ID, color='dark tan')
    model.attach('59900', to=lawn.stud[5], by=('tube', 0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
