"""A 33-piece yellow Formula 1 car, rebuilt from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Formula 1 — lightweight')
    along = spin(UP, 90)

    def put(part, color, x=0, y=0, z=0, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    # Two narrow longitudinal plates are tied together by the cockpit floor.
    put('2445', 'dark bluish grey', z=-100, rotation=along)
    put('3034', 'yellow', z=100, rotation=along)
    put('3035', 'dark bluish grey', y=-8, rotation=along)

    # Crossmembers carry the wheel brackets from their upper studs.
    put('3795', 'yellow', y=-8, z=-140)
    put('3666', 'yellow', y=-8, z=130)
    for z in (-140, 120):
        for side in (-1, 1):
            bracket = put('2458', 'light bluish grey', x=50*side,
                          z=z, rotation=spin(UP, 90*side))
            rim = model.attach('55981', to=bracket.pin[0],
                               by=('socket', 0), slide=9,
                               orient=spin(UP, -90*side),
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')

    # Low front wing, sloping nose and stepped yellow cowling.
    put('3666', 'yellow', y=-8, z=-210)
    put('3298', 'yellow', y=-32, z=-150)
    put('3021', 'yellow', y=-16, z=-110, rotation=along)
    put('3021', 'yellow', y=-16, z=-50, rotation=along)
    put('2412b', 'black', y=-24, z=-130)

    # An open red cockpit between the dark sidepods and yellow rails.
    for side in (-1, 1):
        put('30414', 'dark bluish grey', x=30*side, y=-32,
            rotation=spin(UP, -90*side))
        put('3020', 'yellow', x=40*side, y=-40, rotation=along)
    put('3068b', 'dark red', y=-16)
    put('3020', 'dark bluish grey', y=-16, z=60, rotation=along)
    for x in (-10, 10):
        put('50950', 'yellow', x=x, y=-40, z=70)

    # Raised rear aerofoil, with a single full-width supporting brick.
    put('3010', 'yellow', y=-32, z=130)
    put('43722', 'yellow', x=-30, y=-40, z=140, rotation=spin(UP, -90))
    put('43723', 'yellow', x=30, y=-40, z=140, rotation=spin(UP, 90))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
