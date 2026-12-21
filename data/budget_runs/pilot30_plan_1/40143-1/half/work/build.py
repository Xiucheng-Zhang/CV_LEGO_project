"""A compact, open-window Bricktober bakery using the original inventory."""
from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    m = Assembly('Reduced bakery')

    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Two broad foundation halves, tied by the continuous paving and building.
    for x in (-20, 60):
        put('3035', 'black', x, 0, 10, 90)
    put('3460', 'green', 20, -8, -60)
    for x in (-20, 40):
        put('3023b', 'green', x, -8, -20)
    for x in (-20, 60):
        put('3710', 'light bluish grey', x, -8, -40)
    put('3070b', 'red', 10, -8, -20)
    for x, z in ((-50, -20), (90, -20)):
        put('3024', 'green', x, -8, z)

    # Terrace furniture and planting are small attached assemblies.
    stem = put('64644', 'tan', -30, -48, -60)
    m.attach('4740', color='dark tan', to=stem.open[0], by=('tube', 0), orient=ID)
    for x in (-50, -10):
        put('98138', 'dark red', x, -16, -60)
    pot = put('6141', 'reddish brown', 50, -16, -60)
    m.attach('59900', color='green', to=pot.stud[0], by=('tube', 0), orient=ID)
    for x in (-50, 50):
        pot = put('6141', 'reddish brown', x, -16, -20)
        m.attach('15470', color='bright pink', to=pot.stud[0], by=('tube', 0), orient=ID)
    for x, z in ((90, -20), (70, -60)):
        flower = put('33291', 'bright green', x, -16, z, 45)
        m.attach('6141', color='yellowish green', to=flower.open[0], by=('tube', 0), orient=ID)
    put('64644', 'black', 90, -48, -60)
    for x in (-30, -10, 30):
        put('15573', 'dark bluish grey', x, -8, 10, 90)

    # Ground-storey shell and shop glazing.
    for x in (-50, 50, 90):
        put('3005', 'sand green', x, -24, 20)
    for x in (-40, 20, 80):
        put('98283', 'sand green', x, -24, 80, 180)
    for x in (-50, 90):
        wall = put('32000', 'tan', x, -24, 50, 90)
        if x == 90:
            for i in range(2):
                m.attach('2780', color='black', to=wall.socket[i], by=('pin', 0))
    put('3065', 'trans clear', -20, -32, 10)
    put('3005', 'trans clear', 30, -32, 10)
    for x in (-20, 20):
        put('15208', 'tan', x, -40, 10)
    put('3023b', 'dark tan', 0, -48, 10)
    # This thin awning ridge raises the sign's footing to the first-floor level.
    # The side and rear dark-blue band rests directly on the shop walls.
    for x in (-50, 90):
        put('3710', 'dark blue', x, -32, 50, 90)
    put('3710', 'dark blue', 0, -32, 80)
    put('3020', 'dark blue', 60, -32, 50, 90)

    # Extra plate-height courses support the raised upper building.
    for x in (-50, 90):
        put('3623', 'dark bluish grey', x, -40, 40, 90)
    for x in (-20, 60):
        put('3710', 'dark bluish grey', x, -40, 80)

    # Lower white band, leaving space for the projecting central sign bay.
    put('3023b', 'white', -50, -48, 10, 90)
    put('3023b', 'white', 80, -48, 20)
    for x in (-20, 60):
        put('3710', 'white', x, -48, 80)
    put('3034', 'white', 20, -48, 50)

    for y in (-72, -104):
        for x in (-40, 20, 80):
            put('4216', 'sand blue', x, y, 80, 180)
        for x in (-50, 50, 90):
            put('4216', 'sand blue', x, y, 30, 90)

    sign = put('11211', 'tan', 0, -72, 10)
    board = m.attach('15573', color='dark bluish grey', to=sign.open[0],
                     by=('hole', 0), orient=Pose((1,0,0, 0,0,-1, 0,1,0)))
    m.attach('33125', color='dark orange', to=board.open[0], by=('hole', 0),
             orient=Pose((0,0,-1, -1,0,0, 0,1,0)))

    # Continuous middle cornice with a shallow central window bay.
    for x in (-50, 90):
        put('3623', 'white', x, -80, 60, 90)
    put('3666', 'white', 20, -80, 80)
    for x in (-40, 40, 80):
        put('32028', 'white', x, -80, 20)
    put('3022', 'tan', 0, -80, 20)
    put('4865b', 'trans clear', 0, -104, 10, 180)

    for x in (-20, 60):
        put('3710', 'white', x, -112, 80)
    put('3034', 'white', 20, -112, 50)
    put('4510', 'white', 20, -112, 20)

    # Two tan-edged raised roofs and lower dark strips between/along them.
    for x in (-30, 70):
        for z in (40, 60):
            put('6141', 'light bluish grey', x, -120, z)
    for x in (-20, 60):
        put('3020', 'dark tan', x, -128, 50, 90)
        for z in (30, 70):
            put('85984', 'black', x-10, -128, z, -90)
            put('85984', 'black', x+10, -128, z, 90)
    for z, turn in ((20, 0), (80, 180)):
        put('85984', 'black', 20, -112, z, turn)
    for x in (-50, 90):
        put('54200', 'black', x, -112, 40)
        put('54200', 'black', x, -112, 60, 180)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
