"""A simplified Shell tanker with a structural, hollow tank shell."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Shell tanker - 51 pieces')

    def put(stem, color, x, y, z, angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, -angle))

    # Two tractor axles and one trailer axle; all tyres share a ground plane.
    for z in (-60, 60, 280):
        put('122c01', 'black', 70, -32, z)
        put('4084', 'black', 40, -26, z, 90)
        put('4084', 'black', 100, -26, z, -90)

    # The tank shell itself replaces most of the trailer's internal chassis.
    put('3034', 'black', 70, -48, -20, 90)
    for z in (-60, 60):
        put('3020', 'black', 70, -40, z, 90)
    put('3022', 'black', 70, -40, 280)
    put('3832', 'black', 70, -48, 240, 90)

    # Cab, retaining the decorated doors and the original glazing and roof.
    put('4211', 'red', 70, -64, -60)
    put('3010', 'yellow', 70, -80, -90)
    put('4175', 'black', 70, -88, -90)
    put('3821p60', 'white', 40, -88, -70)
    put('3822p60', 'white', 100, -88, -70)
    put('3010', 'white', 70, -80, -10)
    put('3823', 'trans clear', 70, -136, -70)
    put('4214', 'white', 70, -136, -10)
    put('4213', 'white', 70, -144, -40)

    # A tall front saddle and stepped rear supports restore the tank height.
    put('4209a', 'yellow', 70, -96, 60, 90)
    for y in (-72, -96):
        put('3660b', 'yellow', 60, y, 300, 90)
        put('3660b', 'yellow', 80, y, 300, -90)
    put('3023b', 'red', 70, -104, 50)
    # A long yellow plate continues the stripe between the saddles.
    put('3795', 'yellow', 50, -96, 180, 90)
    for x in (40, 100):
        put('3460', 'red', x, -104, 120, -90)
        put('3666', 'red', x, -104, 260, -90)

    # Full-length white tank, including the original bevelled top and hatches.
    put('3010', 'white', 70, -128, 50)
    put('3001', 'white', 70, -128, 200)
    put('3004', 'white', 70, -128, 330)
    for x in (40, 100):
        for z in (120, 280):
            put('3009', 'white', x, -128, z, -90)
    for x, angle in ((60, 90), (80, -90)):
        for z in (80, 160, 300):
            put('3037', 'white', x, -152, z, angle)
        put('3038', 'white', x, -152, 230, angle)
    for z in (120, 260):
        put('4032a', 'black', 70, -160, z, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
