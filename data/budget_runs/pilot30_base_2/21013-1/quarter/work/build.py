"""Compact Big Ben: columned tower, four clocks and adjoining roofed wing."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Big Ben — compact')
    def put(stem, x, y, z, color='tan', rotation=ID):
        return model.add(stem, pose=move(x, y, z) @ rotation, color=color)

    base = put('3033', 0, 0, 0, 'black')
    put('4162p0g', 0, -8, -50, 'black')
    put('4162', 0, -8, 50, 'light bluish grey')
    for x in (-90, 90):
        put('2431', x, -8, 0, 'light bluish grey', spin(UP, 90))
    put('3021', -50, -8, -20, 'dark green')

    # Three connected 3-by-3 storeys. Recessed grilles evoke the windows.
    def floor(y, reverse=False):
        put('3021', 50, y, 0 if reverse else -20)
        put('3623', 50, y, -30 if reverse else 10)
    floor(-8)
    grille_north = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))
    for story in range(3):
        bottom = -8 - story * 56
        for x in (30, 70):
            for z in (-30, 10):
                lower = put('3062b', x, bottom - 24, z)
                model.attach('3062b', to=lower.open[0], by=('tube', 0), orient=ID, color='tan')
        core = put('4733', 50, bottom - 24, -10, 'black')
        for side, angle in ((2, 0), (4, 90), (3, 180), (1, 270)):
            model.attach('2412b', to=core.open[side], by=('hole', 1),
                         orient=spin(UP, angle) @ grille_north, color='tan')
        floor(bottom - 56, reverse=story % 2 == 0)

    # Original clock housing and its four printed faces.
    for x in (30, 70):
        for z in (-30, 10):
            put('3005', x, -200, z)
    clock_north = Pose((1, 0, 0, 0, 0, -1, 0, 1, 0))
    for x, z, angle in ((50, -30, 0), (70, -10, 90),
                        (50, 10, 180), (30, -10, 270)):
        holder = put('87087', x, -200, z, 'white', spin(UP, angle))
        backing = model.attach('3022', to=holder.open[0], by=('tube', 0),
                               orient=spin(UP, angle) @ clock_north, color='tan')
        model.attach('4150p03', to=backing.stud[0], by=('hole', 0),
                     orient=spin(UP, angle) @ clock_north, color='white')
    floor(-208)
    put('3024', 50, -216, -10, 'dark bluish grey')
    put('3022', 50, -224, -10)
    put('3688', 50, -272, -10, 'dark bluish grey')
    put('59900', 50, -296, -10, 'dark bluish grey')

    # Short parliamentary wing attached to the common display base.
    for y in (-24, -48):
        for z in (10, 30):
            put('3622', -10, y, z)
    for x in (-30, -10, 10):
        put('3004', x, -72, 20, rotation=spin(UP, 90))
    put('3044b', -10, -96, 20, 'dark bluish grey')
    for x in (-30, 10):
        for z in (10, 30):
            put('59900', x, -96, z)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
