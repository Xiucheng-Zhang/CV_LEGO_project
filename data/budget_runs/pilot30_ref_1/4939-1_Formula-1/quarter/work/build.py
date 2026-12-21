from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Formula 1 — 33 pieces')

    def add(part, color, x=0, y=0, z=0, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Three overlapping plates form the narrow chassis and cockpit floor.
    add('3035', 'dark bluish grey', turn=90)
    add('2445', 'dark bluish grey', y=-8, z=-100, turn=90)
    add('3034', 'yellow', y=-8, z=100, turn=90)

    # Transverse plates carry the original four wheel-and-tyre assemblies.
    for z in (-150, -130):
        add('3666', 'dark bluish grey', z=z)
    add('3795', 'yellow', z=120)
    for z in (-140, 120):
        for side in (-1, 1):
            add('2458', 'light bluish grey', x=50*side, y=-24, z=z, turn=90*side)
            rim = add('55981', 'light bluish grey', x=80*side, y=-14, z=z, turn=-90*side)
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Low front wing, sloping nose, and yellow backbone.
    add('3666', 'yellow', y=0, z=-210)
    add('3298', 'yellow', y=-32, z=-170)
    add('3020', 'yellow', y=-16, z=-100, turn=90)

    # Open cockpit with long yellow sides and a dark red seat.
    add('3010', 'yellow', y=-32, z=-50)
    for side in (-1, 1):
        add('30414', 'dark bluish grey', x=30*side, y=-24, z=0, turn=90*side)
        add('2431', 'yellow', x=30*side, y=-32, z=0, turn=90)
    add('3068b', 'dark red', y=-16, z=0)
    add('3666', 'yellow', y=-32, z=-130)

    # Tapered engine deck and a raised, full-width rear spoiler.
    add('41770', 'yellow', x=-20, y=-16, z=80, turn=180)
    add('41769', 'yellow', x=20, y=-16, z=80, turn=180)
    add('3004', 'black', y=-32, z=170)
    add('43722', 'yellow', x=-30, y=-40, z=180, turn=-90)
    add('43723', 'yellow', x=30, y=-40, z=180, turn=90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
