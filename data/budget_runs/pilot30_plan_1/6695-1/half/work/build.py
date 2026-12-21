"""A compact Shell tanker, built only from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced Shell tanker')
    turn = spin(UP, -90)

    def put(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    # Two longitudinal rails, bridged by the tank floor; cab spacer above.
    put('3034', 'black', 0, -8, -20, turn)
    put('3832', 'black', 0, -8, 160, turn)
    put('3020', 'black', 0, -16, -60, turn)
    for z in (-60, 60, 220):
        put('122c01', 'black', 0, 0, z)
        for x, angle in ((-30, -90), (30, 90)):
            put('4084', 'black', x, 6, z, spin(UP, angle))

    # Cab shell; the back window frame hangs from its hinged roof.
    put('4211', 'red', 0, -32, -60)
    for x, part in ((-30, '3821p60'), (30, '3822p60')):
        put(part, 'white', x, -56, -70)
    put('3710', 'red', 0, -32, -90)
    for x in (-30, 30):
        lamp = put('4070', 'white', x, -56, -90)
        model.attach('3024', to=lamp.open[0], by=('hole', 0), color='trans yellow')
    put('3823', 'trans clear', 0, -104, -70)
    holder = put('4214', 'white', 0, -104, -10)
    model.attach('4213', to=holder.hinge[0], by=('hinge', 0), orient=ID, color='white')
    put('4175', 'black', 0, -56, -90)

    # Tank floor and tapered yellow supports.
    put('3795', 'yellow', 0, -16, 60, turn)
    for z in (40, 80, 200, 240):
        put('3660b', 'yellow', -10, -40, z, turn)
        if z != 200:
            put('3660b', 'yellow', 10, -40, z, spin(UP, 90))
    put('3010', 'yellow', 30, -40, 140, turn)
    # Continuous red stripe, twelve studs long.
    for x in (-30, 30):
        if x < 0:
            put('3460', 'red', x, -48, 100, turn)
            put('3710', 'red', x, -48, 220, turn)
        else:
            for z in (80, 200):
                put('3666', 'red', x, -48, z, turn)
        for z in (80, 200):
            put('3009', 'white', x, -72, z, turn)
    # Solid ends and a chamfered roof.
    put('3001', 'white', 0, -72, 60, turn)
    put('3004', 'white', 0, -72, 250)
    for z in (60, 140, 220):
        put('3037', 'white', -10, -96, z, turn)
        put('3037', 'white', 10, -96, z, spin(UP, 90))
    for z in (80, 200):
        put('4032a', 'black', 0, -104, z, turn)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
