"""A compact Island Hopper retaining its hull, twin props, wings and floats."""
from brickagent import Assembly, UP, move, spin


def build():
    m = Assembly('Island Hopper - reduced')

    def put(stem, color, x, y, z, yaw=0):
        return m.add(stem, color=color, pose=move(x, y, z) @ spin(UP, yaw))

    # The white hull rails bridge three black deck plates.
    put('3032', 'black', 0, -8, 0)
    put('50303', 'black', 0, -8, -110)
    put('50303', 'black', 0, -8, 110, 180)
    for x in (-50, 50):
        put('3008', 'white', x, 0, 0, 90)
    put('2626', 'white', 0, 0, -140)
    put('2626', 'white', 0, 0, 140, 180)

    # Tapered red nose and transparent cockpit.
    put('3002', 'red', 0, -32, -90, 90)
    for x, p in ((-1, '6564'), (1, '6565')):
        put(p, 'red', x * 40, -32, -90)
        put(p, 'red', x * 20, -32, -150)
    put('2437', 'trans brown', 0, -64, -70)
    for x in (-50, 50):
        for z in (-20, 60):
            put('2377', 'red', x, -56, z, 90 if x > 0 else -90)
    put('3031', 'light grey', 0, -72, -40)

    # Main wings, with the engine blocks bridging the root/wing seams.
    for s, wing in ((-1, '30355'), (1, '30356')):
        put('3032', 'light grey', s * 80, -64, 0, 90)
        put(wing, 'light grey', s * 240, -64, 0, s * 90)
        engine = put('2458', 'dark grey', s * 120, -88, -50)
        m.attach('30332', to=engine.pin[0], by=('socket', 0),
                 orient=spin((0, 0, 1), 120), color='brown')
        put('3004', 'red', s * 120, -88, 30)
        for x in (100, 140):
            put('3795', 'red', s * x, -96, 0, 90)

        # A single tall strut suspends each tapered white float.
        put('4864ap01', 'black', s * 110, -56, 0, s * 90)
        put('3795', 'red', s * 120, -8, 0, 90)
        put('3660b', 'white', s * 120, 0, -10)
        put('3660b', 'white', s * 120, 0, 10, 180)

    # Rising rear fuselage and the large, distinctive tail surfaces.
    put('32083', 'light grey', 0, -88, 60, 90)
    put('3004', 'red', 0, -32, 110)
    put('4856', 'red', 0, -56, 150)
    put('4857', 'light grey', 0, -80, 140)
    put('4856', 'red', 0, -80, 230)
    put('2413', 'light grey', -90, -88, 260, -90)
    put('2413', 'light grey', 90, -88, 260, 90)
    put('6239', 'black', 0, -96, 270)

    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
