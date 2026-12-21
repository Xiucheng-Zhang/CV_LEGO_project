"""A 66-piece Formula One car, using only the donor model's inventory."""
from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly('Formula One — lightweight')
    turn = spin(UP, 90)
    back = spin(UP, 180)

    def put(stem, color, x, y, z, orient=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ orient)

    # A continuous spine ties the two wide axle carriers to the cockpit floor.
    put('3035', 'dark bluish grey', 0, 0, 0, turn)
    put('2445', 'dark bluish grey', 0, -8, -100, turn)
    put('3020', 'dark bluish grey', 0, -8, 100, turn)
    for z, c in [(-130, 'dark bluish grey'), (110, 'dark bluish grey')]:
        put('3666', c, 0, 0, z)

    # Original wheelbase and track; the rims and tyres have their original seats.
    for x in (-50, 50):
        mount_orientation = spin(UP, 90 if x > 0 else -90)
        wheel_orientation = spin(UP, -90 if x > 0 else 90)
        for z in (-140, 120):
            put('2458', 'light bluish grey', x, -24, z, mount_orientation)
            put('55981', 'light bluish grey', 80 if x > 0 else -80, -14, z, wheel_orientation)
            put('30648', 'rubber black', 80 if x > 0 else -80, -14, z, wheel_orientation)

    # Wide front wing, raked nose, and the raised yellow central fairing.
    put('3666', 'yellow', 0, -16, -210)
    put('3298', 'yellow', 0, -32, -150)
    for x in (-50, 50):
        put('3023b', 'yellow', x, -8, -200, turn)
        put('54200', 'yellow', x, -8, -190)
    for x in (-10, 10):
        put('4070', 'yellow', x, -32, -90, spin(UP, 90 if x > 0 else -90))
    for x in (-10, 10):
        put('3623', 'yellow', x, -40, -90, turn)
    put('3021', 'yellow', 0, -48, -70, turn)
    for x in (-10, 10):
        put('54200', 'yellow', x, -48, -50)
    put('3010', 'yellow', 0, -32, -50)
    put('3666', 'yellow', 0, -32, -130)
    put('2412b', 'black', 0, -40, -150)

    # Sidepods retain the original curved grey flanks with fewer hidden layers.
    for side in (-1, 1):
        put('30414', 'dark bluish grey', side * 30, -24, 40,
            spin(UP, 90 * side))
        rot = (0, -side, 0, -side, 0, 0, 0, 0, -1)
        put('50950', 'dark bluish grey', side * 64, -14, 50, Pose(rot=rot))
        put('3069b', 'dark bluish grey', side * 48, -14, 20,
            Pose(rot=(0, -side, 0, 0, 0, -side, 1, 0, 0)))
        put('4070', 'yellow', side * 30, -24, -30)
        put('3020', 'yellow', side * 40, -32, 0, turn)
        put('2412b', 'light bluish grey', side * 30, -40, 0, turn)
        put('2431', 'yellow', side * 50, -40, 0, turn)

    # Hollow cockpit and tapered rear engine cover.
    put('3068b', 'dark red', 0, -16, 0)
    put('3794a', 'dark red', 0, -8, 30)
    for x in (-10, 10):
        put('4070', 'yellow', x, -32, 70)
    put('41770', 'yellow', -20, -40, 80, back)
    put('41769', 'yellow', 20, -40, 80, back)
    put('3021', 'yellow', 0, -48, 70, turn)
    for x in (-10, 10):
        put('54200', 'yellow', x, -48, 50, back)
    put('3795', 'yellow', 0, -32, 120)

    # The wing is a five-piece clipped assembly, raised behind the rear axle.
    put('3022', 'black', 0, -16, 140)
    put('3023b', 'dark bluish grey', 0, -24, 150)
    handle = put('48336', 'black', 0, -32, 150, back)
    put('2412b', 'black', 0, -40, 150)
    wing = Assembly('rear wing')
    a = 44.03
    # Build in a flat local frame so both clips and wing panels seat precisely.
    for x in (-10, 10):
        wing.add('6019', color='yellow', pose=move(x, 0, 0))
    wing.add('2431', color='yellow', pose=move(0, -16, 0))
    wing.add('43722', color='yellow', pose=move(-30, -8, 10) @ spin(UP, -90))
    wing.add('43723', color='yellow', pose=move(30, -8, 10) @ spin(UP, 90))
    # Clip centre is 20 LDU in front of the wing's local origin.
    model.attach(wing, to=handle.bar[0], by=wing.children[0].clip[0],
                 orient=spin((1, 0, 0), a), slide=-10)
    return model


if __name__ == '__main__':
    from brickagent import check
    car = build()
    check(car)
    car.write('model.mpd')
