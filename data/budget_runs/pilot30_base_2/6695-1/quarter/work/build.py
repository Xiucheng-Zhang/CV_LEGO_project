"""A compact Shell tanker, retaining the cab and the tank's sloping shoulders."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact Shell tanker')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # A single long spine ties the cab, tank and both axles together.
    put('3832', 'black', 0, 8, 40, 90)
    put('3020', 'black', 0, 0, -60, 90)
    for z in (-60, 120):
        put('122c01', 'black', 0, 16, z, 180)
        put('4084', 'black', -30, 22, z, -90)
        put('4084', 'black', 30, 22, z, 90)

    # The printed doors and original windscreen identify the cab.
    put('4211', 'red', 0, -16, -60)
    put('3710', 'red', 0, -16, -90)
    put('3010', 'white', 0, -40, -90)
    put('3821p60', 'white', -30, -40, -70)
    put('3822p60', 'white', 30, -40, -70)
    windscreen = put('3823', 'trans clear', 0, -88, -70)
    model.attach('4213', to=windscreen.open[0], by=('hole', 0), orient=ID, color='white')

    # The yellow reel housing supports the tank and its continuous red rails.
    put('4209a', 'yellow', 0, -40, 60)
    for x in (-30, 30):
        put('3460', 'red', x, -48, 100, 90)
        put('3009', 'white', x, -72, 80, 90)
    # Close the rear face with one wide brick instead of several small pieces.
    put('3001', 'white', 0, -72, 160)
    for z in (60, 140):
        put('3037', 'white', -10, -96, z, -90)
        put('3037', 'white', 10, -96, z, 90)
    put('4032a', 'black', 0, -104, 100)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
