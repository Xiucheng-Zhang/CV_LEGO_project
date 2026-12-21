"""Compact, 82-piece reconstruction of the six-wheeled space laboratory."""
from brickagent import Assembly, Pose, ID, move, spin, UP


def build():
    model = Assembly('All-terrain mobile laboratory')

    def put(part, color, x, y, z, rotation=0):
        orient = spin(UP, -rotation) if isinstance(rotation, (int, float)) else Pose(rot=rotation)
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    # The two long Technic rails retain the original wheelbase.
    put('3035', 'black', 0, 0, 0)
    for side in (-1, 1):
        put('3895', 'black', side * 70, -24, 80, 90)
        put('3622', 'white', side * 50, -24, 10, 90)
        put('3666', 'white', side * 70, -32, 160, 90)
        put('3010', 'white', side * 70, -56, 60, 90)
        put('3622', 'white', side * 70, -56, 150, 90)
        for z in (0, 80, 160):
            put('3749', 'light grey', side * 80, -14, z, 180 if side < 0 else 0)
            put('3482', 'light grey', side * 90, -14, z, -side * 90)
            put('3483', 'rubber black', side * 90, -14, z, -side * 90)
    put('3034', 'white', 0, -32, 80)
    put('3009', 'white', 0, -56, 90)

    # Transparent, two-stage sloped driving compartment.
    put('4228', 'trans dark blue', 0, -48, -30)
    put('3666', 'white', 0, -56, -110)
    for side in (-1, 1):
        put('3710', 'white', side * 50, -56, -40, 90)
        put('3010', 'trans dark blue', side * 50, -80, -20, 90)
    put('3939', 'trans dark blue', 0, -80, -70)
    put('3939', 'trans dark blue', 0, -104, -30)
    for side in (-1, 1):
        put('3024', 'trans red', side * 50, -112, -30)
        put('3957a', 'black', side * 70, -64, 70)

    # Large window frames replace much of the original layered cabin wall.
    put('3036', 'blue', 0, -64, 160, 90)
    for side in (-1, 1):
        put('3009', 'blue', side * 50, -88, 140, 90)
        put('3004', 'blue', side * 30, -88, 220, 90)
        put('3039p23', 'blue', side * 20, -88, 90, 180)
        put('3660b', 'blue', side * 30, -112, 220, -side * 90)
        put('3039p34', 'blue', side * 50, -136, 220, side * 90)
        put('3004p20', 'blue', side * 50, -160, 220, -side * 90)
        put('3005', 'blue', side * 50, -112, 90)
        put('3004', 'blue', side * 50, -136, 100, 90)
        put('3004p90', 'blue', side * 50, -160, 100, -side * 90)
        frame = put('4033', 'blue', side * 50, -160, 160, -side * 90)
        model.attach('3855b', to=frame.hinge[0], by=('hinge', 0), orient=spin(UP, side * 90), color='trans yellow')
    frame = put('4033', 'blue', 0, -160, 90)
    model.attach('3855b', to=frame.hinge[0], by=('hinge', 0), orient=ID, color='trans yellow')
    put('3036', 'trans yellow', 0, -168, 160, 90)

    # Rear engines hang from the cabin floor through the original brackets.
    bracket_rotation = (-1, 0, 0, 0, 0, 1, 0, 1, 0)
    engine_rotation = (0, 0, 1, 1, 0, 0, 0, 1, 0)
    for side in (-1, 1):
        put('3956', 'white', side * 60, -28, 240, bracket_rotation)
        put('3943b', 'black', side * 60, -28, 248, engine_rotation)

    # Full-sized paired scanner dishes and their shared upright frame.
    for z in (110, 210):
        put('4070', 'light grey', -10, -192, z, 90)
        put('3710', 'light grey', -24, -212, z, (0, 1, 0, 1, 0, 0, 0, 0, -1))
        put('3960', 'light grey', -8, -242, z, (0, 1, 0, 0, 0, -1, -1, 0, 0))
        put('3062b', 'trans green', 8, -242, z, (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put('3666', 'light grey', -16, -242, 160, (0, 1, 0, 0, 0, -1, -1, 0, 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
