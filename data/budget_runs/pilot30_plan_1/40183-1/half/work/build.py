"""A 75-piece miniature town hall, using only the original inventory."""
from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly('Reduced Town Hall')

    def put(stem, color, x, y, z, angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    base = put('3036', 'black', -10, 0, -20, 90)
    # Street, verge and furniture.
    for z in (-70, -50):
        put('3710', 'light bluish grey', -10, -8, z)
    put('3666', 'light bluish grey', -10, -8, -30)
    for x in (-50, 30):
        put('3023b', 'green', x, -8, -90)
    put('2412b', 'white', -10, -8, -90)
    put('64644', 'black', -60, -48, -90)
    steps = put('3021', 'tan', -10, -16, -30, 90)
    for x, angle in ((-40, 0), (20, 0)):
        pedestal = put('3024', 'white', x, -16, -50)
        model.attach('33320', to=pedestal.stud[0], by=('hole', 0),
                     orient=spin(UP, angle), color='dark bluish grey')
    for x in (-60, 40):
        leaf = put('33291', 'bright green', x, -16, -30, 45)
        model.attach('6141', to=leaf.open[0], by=('tube', 0),
                     orient=ID, color='red')

    # Gray foundation, capped by three interlocking floor plates.
    for x in (-40, 20):
        put('3622', 'light bluish grey', x, -24, 50)
    for x in (-60, 40):
        put('32000', 'light bluish grey', x, -24, 20, 90)
        put('3005', 'light bluish grey', x, -24, -10)
    for x in (-50, -10, 30):
        put('3021', 'tan', x, -32, 30, 90)

    # Window apertures are left open between the tan piers.
    for top in (-56, -88):
        put('3003', 'tan', -10, top, 40)
        for x in (-60, 40):
            put('3005', 'tan', x, top, 50)
            put('2921', 'tan', x, top, 10)
        for x in (-30, 10):
            put('3065', 'trans clear', x, top, 10)
        for x in (-40, 20):
            put('3021', 'white', x, top - 8, 40)
        for x in (-50, -10, 30):
            put('32028', 'white', x, top - 8, 10)

    # Front portico: its columned fence reaches from the steps to the cornice.
    put('15332', 'white', -10, -64, -30)
    for x in (-30, 10):
        put('32028', 'white', x, -72, -30)
    # Reuse a tower spacer under the raised middle of the pediment.
    put('3022', 'tan', -10, -80, -20)
    for x in (-40, -20, 0, 20):
        height = -80 if x in (-20, 0) else -72
        put('54200', 'sand green', x, height, -30, -90 if x < -10 else 90)

    for x in (-60, -40, 20, 40):
        put('54200', 'sand green', x, -96, 10)
    for x in (-60, -20, 0, 40):
        put('54200', 'sand green', x, -96, 50, 180)
    for x in (-60, 40):
        put('3005', 'tan', x, -120, 30)

    # Tower lower stage, upper clock stage, and dome.
    for z in (10, 30):
        put('3004', 'tan', -10, -120, z)
    put('3004', 'tan', -10, -144, 30)
    clock_mount = put('11211', 'tan', -10, -144, 10)
    put('3022', 'tan', -10, -152, 20)
    put('30367b', 'light bluish grey', -10, -176, 20)
    # Upright clock, with its back seated on both front-facing hollow studs.
    clock_orientation = Pose(rot=(0, 0, 1, 1, 0, 0, 0, 1, 0))
    model.attach('4150p03', to=clock_mount.open[0], by=('hole', 0),
                 orient=clock_orientation, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
