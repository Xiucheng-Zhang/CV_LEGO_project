"""A 33-piece yellow Formula 1 car, using only the donor set."""
from brickagent import Assembly, UP, move, spin


def build():
    car = Assembly('Formula 1 lightweight')
    def put(part, color, x, y, z, angle=0):
        return car.add(part, color=color, pose=move(x,y,z) @ spin(UP, angle))

    # Overlapping upper spine stitches the two floor sections together.
    put('2445', 'dark bluish grey', 0, 0, -100, 90)
    put('3035', 'dark bluish grey', 0, 0, 100, 90)
    put('3034', 'yellow', 0, -8, 20, 90)
    put('3666', 'dark bluish grey', 0, 8, -150)
    put('3666', 'dark bluish grey', 0, 8, -130)
    put('3795', 'yellow', 0, 8, 120)

    # Four original pin-mounted wheels.
    for z in (-140, 120):
        for x in (-50, 50):
            mount = put('2458', 'light bluish grey', x, -16, z, 90 if x>0 else -90)
            rim = car.attach('55981', to=mount.pin[0], by=('socket',0),
                             orient=spin(UP,-90 if x>0 else 90), slide=9,
                             color='light bluish grey', seat='center')
            car.attach('30648', to=rim.fixed[0], by=('fixed',0), color='rubber black')

    # Front aerofoil and tapered nose.
    put('3666', 'yellow', 0, 8, -210)
    put('3298', 'yellow', 0, -24, -170)
    put('3020', 'yellow', 0, -8, -100, 90)
    put('41769', 'yellow', -20, -16, -80)
    put('41770', 'yellow', 20, -16, -80)

    # Side pods frame a recessed, dark red cockpit.
    put('3068b', 'dark red', 0, -16, 0)
    for x in (-30,30):
        put('30414', 'dark bluish grey', x, -24, 20, 90 if x>0 else -90)
        put('3666', 'yellow', x, -32, 0, 90)
    for x in (-10,10):
        put('50950', 'yellow', x, -32, 90)

    # Full-width elevated rear aerofoil.
    put('3010', 'yellow', 0, -24, 150)
    put('43722', 'yellow', -30, -32, 160, -90)
    put('43723', 'yellow', 30, -32, 160, 90)
    return car


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
