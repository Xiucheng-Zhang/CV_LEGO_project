"""A reduced-piece Big Ben with a full-height clock tower and palace wing."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly('Big Ben — reduced')

    def put(part, x, y, z, color='tan', turn=0):
        return model.add(part, pose=move(x, y, z) @ spin(UP, turn), color=color)

    # The two original base plates, tied together by the border tiles.
    for x in (-60, 60):
        put('3033', x, -8, 0, 'black', 90)
    for z in (-90, 90):
        put('4162p0g' if z == -90 else '4162', 0, -16, z, 'black')
    for x in (-110, 110):
        put('4162', x, -16, 0, 'black', 90)
    put('4162', 0, -16, -70, 'light bluish grey')
    for x in (-90, 90):
        put('4162', x, -16, 0, 'light bluish grey', 90)
    for x in (-60, -20):
        put('3021', x, -16, -30, 'dark green', 90)

    # Shift the masonry half a stud to seat directly on the base, avoiding
    # the original's sixteen jumper plates.
    def floor(y, reverse=False):
        put('3021', 50, y, -40 if reverse else -20)
        put('3623', 50, y, -10 if reverse else -50)

    floor(-16)
    # Four corner shafts and four vertically mounted grille windows per bay.
    for level in range(5):
        bottom = -16 - level * 56
        height = 72 if level == 4 else 48
        for y in range(bottom - 24, bottom - height - 1, -24):
            for x in (30, 70):
                for z in (-50, -10):
                    put('3005' if level < 2 else '3062b', x, y, z)
        core = put('4733', 50, bottom - 24, -30, 'black')
        # Each grille fits directly on the core, eliminating its backing plate.
        orientations = (
            (1, (0, 1, 0, 1, 0, 0, 0, 0, -1)),
            (2, (0, 0, 1, 1, 0, 0, 0, 1, 0)),
            (3, (0, 0, -1, 1, 0, 0, 0, -1, 0)),
            (4, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
        )
        for index, rot in orientations:
            model.attach('2412b', to=core.open[index], by=('hole', 1),
                         orient=Pose(rot=rot), color='tan')
        floor(bottom - height - 8, reverse=level % 2 == 0)

    # Four clock faces, each mounted on its own side-stud brick.
    for x in (30, 70):
        for z in (-50, -10):
            put('3005', x, -344, z)
    for x, z, turn, rot in (
        (50, -50, 0, (1,0,0, 0,0,-1, 0,1,0)),
        (70, -30, 90, (0,-1,0, 0,0,-1, 1,0,0)),
        (50, -10, 180, (-1,0,0, 0,0,-1, 0,-1,0)),
        (30, -30, -90, (0,1,0, 0,0,-1, -1,0,0)),
    ):
        support = put('87087', x, -344, z, 'white', turn)
        # A 2x2 backing plate is centered on the side stud using its tube.
        backing = model.attach('3022', to=support.open[0], by=('tube', 0),
                               orient=Pose(rot=rot), color='tan')
        model.attach('4150p03', to=backing.stud[0], by=('hole', 0),
                     orient=Pose(rot=rot), color='white')
    floor(-352, True)

    # Stepped crown and steep slate spire.
    for x in (30, 70):
        for z in (-50, -10):
            put('3005', x, -376, z)
    floor(-384)
    put('3623', 50, -392, -30, 'dark bluish grey', 90)
    for x in (30, 70):
        for z in (-50, -10):
            put('6141', x, -392, z, 'dark bluish grey')
    put('3024', 50, -400, -30, 'black')
    put('3022', 50, -408, -30)
    put('3688', 50, -456, -30, 'dark bluish grey')
    put('59900', 50, -480, -30, 'dark bluish grey')

    # Broad low palace wing. Long bricks replace pairs of separate columns.
    def wing_floor(y):
        for x in (-20, 20, 60):
            put('3021', x, y, 50, turn=90)
        put('3623', -50, y, 50, turn=90)
    wing_floor(-16)
    for x in (-30, 50):
        for z in (30, 70):
            put('3622', x, -40, z)
    wing_floor(-72)
    for y in (-64, -96, -120):
        for x in (-50, -10, 30, 70):
            for z in (30, 70):
                put('3062b', x, y, z)
    wing_floor(-128)
    # Roof ridges and pinnacles retain the Gothic outline with few parts.
    for x in (-30, 10):
        put('3044b', x, -152, 40, 'dark bluish grey')
    put('3044b', 70, -152, 60, 'dark bluish grey')
    for x in (-50, -10, 70):
        put('59900', x, -152, 30)
    # A short ridge extends the wing roof toward the tower.
    put('3623', 50, -136, 30, turn=90)
    put('3044b', 50, -160, 20, 'dark bluish grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
