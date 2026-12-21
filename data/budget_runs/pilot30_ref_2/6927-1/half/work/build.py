"""A simplified six-wheeled planetary communications rover."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    model = Assembly('All-terrain communications rover')
    quarter = spin(UP, 90)

    def add(stem, color, xyz, rot=ID):
        return model.add(stem, color=color, pose=move(*xyz) @ rot)

    # Two long chassis rails carry all three axles on each side.
    add('3035', 'black', (0, 0, 0))
    for side in (-1, 1):
        add('3895', 'black', (side * 70, -24, 80), quarter)
        for z in (0, 80, 160):
            add('3749', 'light grey', (side * 80, -14, z),
                ID if side == 1 else spin(UP, 180))
            wheel_rot = spin(UP, side * 90)
            add('3482', 'light grey', (side * 90, -14, z), wheel_rot)
            add('3483', 'rubber black', (side * 90, -14, z), wheel_rot)
        add('3010', 'white', (side * 70, -48, 40), quarter)
        for z in (110, 170):
            add('3622', 'white', (side * 70, -48, z), quarter)
        add('3010p04', 'white', (side * 70, -72, 40),
            spin(UP, side * 90))
    add('3034', 'white', (0, -56, 160))
    add('3036', 'blue', (0, -64, 160), quarter)

    # Preserve the long, stepped transparent cockpit with a white perimeter.
    add('4228', 'trans dark blue', (0, -48, -30))
    for side in (-1, 1):
        add('3710', 'white', (side * 50, -56, -40), quarter)
        add('3010', 'trans dark blue', (side * 50, -80, -20), quarter)
    add('3666', 'white', (0, -56, -110))
    add('3939', 'trans dark blue', (0, -80, -70))
    add('3939', 'trans dark blue', (0, -104, -30))

    # Cabin: full-height window frames replace the original hinged roof layers.
    for side in (-1, 1):
        add('3009', 'blue', (side * 50, -88, 140), quarter)
        add('3004', 'blue', (side * 30, -88, 220), quarter)
        add('3005', 'blue', (side * 50, -112, 90))
        add('3004', 'blue', (side * 50, -136, 100), quarter)
        add('3004p90', 'blue', (side * 50, -160, 100), spin(UP, side * 90))
        add('3660b', 'blue', (side * 30, -112, 220), spin(UP, side * 90))
        add('3039p34', 'blue', (side * 50, -136, 220), spin(UP, -side * 90))
        add('3004p20', 'blue', (side * 50, -160, 220), spin(UP, side * 90))
        frame = add('4033', 'blue', (side * 50, -160, 160), spin(UP, side * 90))
        model.attach('3855b', to=frame.hinge[0], by=('hinge', 0),
                     orient=spin(UP, side * 90), color='trans yellow')
    add('3010', 'blue', (0, -88, 90))
    frame = add('4033', 'blue', (0, -160, 90))
    model.attach('3855b', to=frame.hinge[0], by=('hinge', 0), orient=ID,
                 color='trans yellow')
    add('3036', 'trans yellow', (0, -168, 160), quarter)

    # Twin roof dishes, including their original rigid gantry.
    for z in (110, 210):
        add('4070', 'light grey', (-10, -192, z),
            Pose((0,0,1, 0,1,0, -1,0,0)))
        add('3710', 'light grey', (-24, -212, z),
            Pose((0,1,0, 1,0,0, 0,0,-1)))
        add('3960', 'light grey', (-8, -242, z),
            Pose((0,1,0, 0,0,-1, -1,0,0)))
        add('3062b', 'trans green', (8, -242, z),
            Pose((0,1,0, 0,0,-1, -1,0,0)))
    add('3666', 'light grey', (-16, -242, 160),
        Pose((0,1,0, 0,0,-1, -1,0,0)))

    # Rear thruster cones mount directly to the cabin floor.
    for side in (-1, 1):
        add('3956', 'white', (side * 60, -44, 240),
            Pose((-1,0,0, 0,0,1, 0,1,0)))
        add('3943b', 'black', (side * 60, -44, 248),
            Pose((0,0,1, 1,0,0, 0,1,0)))
    # Recognizable exterior fittings: access ladders, aerials, and red lights.
    for side in (-1, 1):
        add('4175', 'black', (side * 70, -88, 40), spin(UP, side * 90))
        add('3957a', 'black', (side * 70, -80, 70))
        add('3024', 'trans red', (side * 70, -80, 30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
