"""A compact Shell tanker using the original model's parts."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('compact_shell_tanker')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Two overlapping long plates carry the cab and the shortened tank.
    put('3034', 'black', 0, -8, -20, 90)
    put('3832', 'black', 0, -16, 100, 90)
    put('3022', 'black', 0, -8, 160)
    for z in (-60, 40, 160):
        put('122c01', 'black', 0, 0, z)
        # Seat the offset tyres on the moulded wheel hubs.
        put('4084', 'black', -30, 6, z, -90)
        put('4084', 'black', 30, 6, z, 90)

    put('3020', 'black', 0, -16, -60, 90)
    # Retain the printed doors, glazed windscreen, hinged roof and headlights.
    put('4211', 'red', 0, -32, -60)
    put('3710', 'red', 0, -32, -90)
    put('3023b', 'red', 0, -32, -10)
    put('3010', 'white', 0, -56, -10)
    for x in (-30, 30):
        lamp = put('4070', 'white', x, -56, -90)
        model.attach('3024', to=lamp.open[0], by=('hole', 0), color='trans yellow')
    put('3821p60', 'white', -30, -56, -70)
    put('3822p60', 'white', 30, -56, -70)
    put('3023b', 'black', 0, -40, -90)
    put('4175', 'black', 0, -48, -90)
    put('3823', 'trans clear', 0, -104, -70)
    put('4214', 'white', 0, -104, -10)
    put('4213', 'white', 0, -112, -40)

    # Seven-stud tank, with the original yellow chamfer and red belt.
    put('3795', 'yellow', 0, -24, 100, 90)
    put('3023b', 'yellow', 0, -24, 170)
    for x, turn in ((-10, -90), (10, 90)):
        for z in (60, 100, 140):
            put('3660b', 'yellow', x, -48, z, turn)
        put('3665a', 'yellow', x, -48, 170, turn)
    for x in (-30, 30):
        put('3666', 'red', x, -56, 120, 90)
        put('3009', 'white', x, -80, 120, 90)
    put('3710', 'red', 0, -56, 50)
    put('3023b', 'red', 0, -56, 170)
    put('3010', 'white', 0, -80, 50)
    put('3004', 'white', 0, -80, 170)
    for x, turn in ((-10, -90), (10, 90)):
        put('3037', 'white', x, -104, 80, turn)
        put('3038', 'white', x, -104, 150, turn)
    put('4032a', 'black', 0, -112, 120)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
