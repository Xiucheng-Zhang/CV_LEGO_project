"""A 33-piece Formula 1 car, using only the original set's inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Formula 1 — reduced')

    def put(stem, color, x=0, y=0, z=0, turn=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # Two long chassis plates are tied together by the broad cockpit floor.
    put('2445', 'dark bluish grey', y=-8, z=-80, turn=90)
    put('3034', 'yellow', y=-8, z=120, turn=90)
    put('3035', 'dark bluish grey', y=0, z=20, turn=90)
    put('3795', 'yellow', y=-16, z=-140)
    put('3666', 'yellow', y=-16, z=150)

    # Four original pin-mounted wheels, with the full-size tyres retained.
    for z in (-140, 140):
        for x in (-50, 50):
            holder = put('2458', 'light bluish grey', x, -8, z,
                         90 if x > 0 else -90)
            rim = model.attach('55981', color='light bluish grey',
                               to=holder.pin[0], by=('socket', 0),
                               orient=spin(UP, -90 if x > 0 else 90),
                               slide=9)
            model.attach('30648', color='rubber black',
                         to=rim.fixed[0], by=('fixed', 0))

    # Front wing, sloping nose, and the narrow stepped upper body.
    put('3666', 'yellow', y=-16, z=-190)
    put('3298', 'yellow', y=-40, z=-150)
    put('3021', 'yellow', y=-16, z=-70, turn=90)
    put('3021', 'yellow', y=-24, z=-110, turn=90)

    # Sidepods frame a low, dark-red open cockpit.
    for x in (-30, 30):
        put('30414', 'dark bluish grey', x, -24, 0,
            90 if x > 0 else -90)
        put('3020', 'yellow', 40 if x > 0 else -40, -32, 0, 90)
    put('3068b', 'dark red', y=-16, z=0)

    # Tapered rear body and paired curved engine fairings.
    put('41770', 'yellow', -20, -16, 80, 180)
    put('41769', 'yellow', 20, -16, 80, 180)
    for x in (-10, 10):
        put('50950', 'yellow', x, -40, 90, 180)

    # Raised, wide rear aerofoil.
    put('3010', 'yellow', y=-32, z=170)
    put('43722', 'yellow', -30, -40, 180, -90)
    put('43723', 'yellow', 30, -40, 180, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
