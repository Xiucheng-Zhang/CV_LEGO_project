from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Big Ben — compact')
    base = model.add('3033', color='black')
    tower_x, tower_z = 50, -10
    support = base.stud.near((tower_x, 0, tower_z))

    # A fluted shaft: four vertical grilles around each two-brick core.
    for level in range(3):
        core = model.attach('4733', to=support, by=('hole', 0), orient=ID, color='black')
        for side in range(1, 5):
            model.attach('2412b', to=core.open[side], by=('hole', 1),
                         align=((1, 0, 0), (0, 1, 0)), color='tan')
        upper = model.attach('3005', to=core.open[0], by=('hole', 0), orient=ID, color='tan')
        support = upper.stud[0]

    neck = model.attach('6141', to=support, by=('tube', 0), orient=ID, color='tan')
    deck = model.attach('3022', to=neck.stud[0], by=('tube', 0), orient=ID, color='tan')
    # Four outward-facing white bricks form a compact clock chamber.
    clocks = []
    for dx, dz, angle in ((-10, -10, 0), (10, -10, 90),
                          (10, 10, 180), (-10, 10, -90)):
        brick = model.attach('87087', to=deck.stud.near((tower_x + dx, -160, tower_z + dz)),
                             by=('hole', 0), orient=spin(UP, angle), color='white')
        clocks.append(brick)
        # A perimeter hole places the face midway along its wall.
        model.attach('4150p03', to=brick.open[0], by=('hole', 1),
                     align=((0, 0, 1), (0, -1, 0)), color='white')
    cornice = model.attach('3022', to=clocks[0].stud[0], by=('hole', 0), orient=ID, color='tan')
    cornice = model.attach('3022', to=cornice.stud[0], by=('hole', 0), orient=ID, color='tan')
    roof = model.attach('3688', to=cornice.stud[0], by=('hole', 0), orient=ID, color='dark bluish grey')
    model.attach('59900', to=roof.open[0], by=('tube', 0), orient=ID, color='dark bluish grey')

    # Low palace wing with a pitched roof and two corner pinnacles.
    for z in (10, 30):
        lower = model.attach('3622', to=base.stud.near((-10, 0, z)), by=('hole', 0), orient=ID, color='tan')
        model.attach('3622', to=lower.stud[0], by=('hole', 0), orient=ID, color='tan')
    cap = model.add('3021', pose=move(10, -56, 20), color='tan')
    for x in (10, 30):
        model.attach('3044b', to=cap.stud.near((x, -56, 10)), by=('hole', 0), orient=ID, color='dark bluish grey')
    for z in (10, 30):
        model.attach('59900', to=cap.stud.near((-10, -56, z)), by=('tube', 0), orient=ID, color='tan')

    model.attach('3021', to=base.stud.near((-50, 0, -30)), by=('hole', 0), orient=ID, color='dark green')
    model.attach('4162p0g', to=base.stud.near((-50, 0, -50)), by=('hole', 0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
