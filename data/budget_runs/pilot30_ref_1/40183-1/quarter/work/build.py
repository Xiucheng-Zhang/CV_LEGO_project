"""A 38-piece reduction of the Bricktober town hall."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    model = Assembly('Town hall — 38 pieces')

    def put(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    # The original paving footprint, with a shallower six-stud-wide building.
    put('3036', 'black', 0, 0, -20, spin(UP, 90))
    for x in (-30, 30):
        put('3622', 'light bluish grey', x, -24, 50)
        put('32000', 'light bluish grey', -40 if x < 0 else 40, -24, 30)

    # Two stories. The gaps beside the central wall read as paired windows.
    for y in (-48, -80):
        if y == -48:
            for x in (-10, 10):
                put('3005', 'tan', x, y, 50)
        else:
            put('3003', 'tan', 0, y, 40)
        for x in (-50, 50):
            put('3004', 'tan', x, y, 40, spin(UP, 90))
        for x in (-30, 30):
            put('3021', 'white', x, y - 8, 40)

    # Tall square clock turret, retaining the printed clock and silver dome.
    put('3003', 'tan', 0, -112, 40)
    clock_mount = put('11211', 'tan', 0, -136, 30)
    for x in (-10, 10):
        put('3005', 'tan', x, -136, 50)
    put('3022', 'tan', 0, -144, 40)
    put('30367b', 'light bluish grey', 0, -168, 40)
    clock_orientation = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0), (0, 0, 0))
    model.attach('4150p03', to=clock_mount.open[0], by=('hole', 0),
                 orient=clock_orientation, color='white')

    # Sand-green roof shoulders.
    for x, angle in ((-30, -90), (30, 90)):
        for z in (30, 50):
            put('54200', 'sand green', x, -88, z, spin(UP, angle))

    for x in (-50, 50):
        put('54200', 'sand green', x, -88, 30)

    # Projecting classical entrance and small pediment.
    put('3021', 'tan', 0, -8, -10, spin(UP, 90))
    put('15332', 'white', 0, -56, 10)
    for x in (-20, 20):
        put('32028', 'white', x, -64, 10)
    for x, angle in ((-10, -90), (10, 90)):
        put('54200', 'sand green', x, -64, 10, spin(UP, angle))

    # Original street-edge green beds and lamppost.
    for x in (-40, 40):
        put('3023b', 'green', x, -8, -90)
    put('64644', 'black', -50, -48, -90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
