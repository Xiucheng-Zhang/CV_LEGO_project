"""Compact Shell tanker, using only 26 pieces from the source inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('compact_shell_tanker')

    def put(part, color, x, y, z, angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Long central chassis and three complete wheel assemblies.
    put('3832', 'black', 0, 0, 60, 90)
    for z in (-20, 60, 140):
        put('122c01', 'black', 0, 8, z)

    # Glazed cab with the original white hinged roof.
    put('3001', 'white', 0, -24, -40)
    put('3010', 'white', 0, -24, 30)
    put('3823', 'trans clear', 0, -72, -30)
    put('4214', 'white', 0, -72, 30)
    put('4213', 'white', 0, -80, 0)

    # Yellow tank saddles and the red side stripes.
    for z in (80, 140):
        for x, angle in ((-10, -90), (10, 90)):
            put('3660b', 'yellow', x, -24, z, angle)
    for x in (-30, 30):
        put('3460', 'red', x, -32, 140, 90)
        put('3009', 'white', x, -56, 140, 90)
    put('3004', 'white', 0, -56, 70)
    put('3010', 'white', 0, -56, 210)

    # Sloped shoulders and black filler caps.
    for z in (100, 180):
        for x, angle in ((-10, -90), (10, 90)):
            put('3037', 'white', x, -80, z, angle)
        put('4032a', 'black', 0, -88, z)
    put('3020', 'black', 0, -8, 0)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
