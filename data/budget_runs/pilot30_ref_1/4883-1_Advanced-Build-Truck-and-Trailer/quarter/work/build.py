"""A compact cab-over tractor and low trailer, using 51 original pieces."""
from brickagent import Assembly, UP, move, spin


def build():
    m = Assembly('Red truck and trailer')

    def put(stem, color, x, y, z, turn=0):
        return m.add(stem, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Long plates replace the original layered frames.
    put('3029', 'black', 0, -40, 60, 90)
    put('3020', 'red', 0, -32, -40)
    put('3032', 'dark bluish grey', 0, -32, 440, 90)
    put('3032', 'dark bluish grey', 0, -32, 560, 90)
    put('3035', 'black', 0, -40, 500, 90)
    put('2445', 'black', 0, -48, 280, 90)
    put('3020', 'red', 0, -40, 380)

    # The original larger tyres remain on the tractor's tandem rear axles.
    for z, y, tyre in [(-60, -24, '30648'), (80, -32, '30391'),
                       (160, -32, '30391'), (440, -24, '30648'),
                       (600, -24, '30648')]:
        axle = put('6249', 'dark bluish grey', 0, y, z)
        for i, angle in [(0, -90), (1, 90)]:
            rim = m.attach('51377', to=axle.pin[i], by=('socket', 0),
                           orient=spin(UP, angle), color='metallic silver')
            m.attach(tyre, to=rim.fixed[0], by=('fixed', 0),
                     color='rubber black')

    # Six-stud-wide cab, with two solid courses below the glazing.
    put('3032', 'red', 0, -48, 0)
    for y in (-72, -96):
        for x in (-50, 50):
            put('3010', 'red', x, y, 0, 90)
        put('3010', 'red', 0, y, -30)
    put('4176', 'trans brown', 0, -144, -10)
    put('4864a', 'trans brown', -50, -144, 20, 90)
    put('4864a', 'trans brown', 50, -144, 20, -90)
    put('3032', 'red', 0, -152, 0)
    put('43710', 'red', 30, -176, 30)
    put('43711', 'red', -30, -176, 30)
    put('3039', 'red', 0, -176, -10)

    # A widened loading platform and the two raised red side rails.
    put('3032', 'red', 0, -56, 340)
    for x in (-50, 50):
        put('3005', 'red', x, -80, 330)
        put('3710', 'red', x, -88, 340, 90)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
