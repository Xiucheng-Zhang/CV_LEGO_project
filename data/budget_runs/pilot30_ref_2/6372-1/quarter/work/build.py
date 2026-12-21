"""A compact, open-backed town house with a stepped roof and garden patio."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Town house — 55 pieces')

    def put(stem, color, x, y, z, turn=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ (spin(UP, turn) if turn else ID))

    put('3857', 'green', 0, 0, 0)
    # The long blue bricks replace the many small wall bricks.
    for x in (-110, 70):
        for level in range(5):
            put('3008' if level < 2 else '3009', 'blue',
                x, -24 * (level + 1), 80 if level < 2 else 60, 90)
    for x in (-60, 20):
        put('4347c01', 'yellow', x, -120, 10)
    put('3028', 'blue', -20, -128, 60)

    # Recessed upstairs windows and the shallow eave below them.
    for x in (-40, 0):
        put('3081bc01', 'yellow', x, -176, 30, 180)
    for x in (-110, 70):
        for y in (-152, -176):
            put('3622', 'blue', x, y, 90, 90)
        put('3004', 'blue', x, -200, 120, 90)
        put('3005', 'blue', x, -224, 130)
    for stem, x in [('3297', -80), ('3297', 0), ('3298', 60)]:
        put(stem, 'red', x, -152, 10)
    for level in range(3):
        for x in (-100, -20, 60):
            put('3297', 'red', x, -200 - 24 * level, 50 + 40 * level)

    # A square red chimney with a pair of dark pots.
    put('3003', 'red', 60, -272, 120)
    for x in (50, 70):
        put('3062b', 'black', x, -296, 110)

    # The single-storey entrance wing.
    for level in range(5):
        put('3010', 'blue', -310, -24 * (level + 1), 60, 90)
    put('3861c', 'yellow', -170, -120, 30, 90)
    put('3033', 'red', -240, -128, 60)

    # Low terrace wall, patio furniture, striped parasol, and mailbox.
    put('3009', 'blue', 180, -24, 110)
    end = put('3010', 'blue', 280, -24, 110)
    antenna = model.attach('3957a', to=end.stud[-1], color='light grey')
    model.attach('3960p04', to=antenna.bar[0], by=('cross', 0),
                 orient=ID, slide=40, color='white')
    put('3031', 'white', 200, -8, -20)
    put('4079', 'white', 280, -8, -20, 90)
    put('3022', 'black', -260, -8, -100)
    box = put('4345ap03', 'yellow', -260, -56, -100)
    model.attach('4346p03', to=box.hinge[0], by=('hinge', 0), orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
