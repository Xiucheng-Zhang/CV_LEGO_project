"""Reduced-piece classic six-wheel planetary laboratory."""
from brickagent import Assembly, Pose, ID, move, spin, UP


def build():
    model = Assembly('Planetary survey rover')
    def put(part, color, xyz, rot=ID):
        return model.add(part, color=color, pose=move(*xyz) @ rot)
    rz = spin(UP, -90)
    rn = spin(UP, 90)
    back = spin(UP, 180)

    # Two continuous chassis rails carry all six original wheels.
    put('3035', 'black', (0, 0, 0))
    for side in (-1, 1):
        put('3895', 'black', (70*side, -24, 80), rn)
        for z in (0, 80, 160):
            put('3749', 'light grey', (80*side, -14, z), back if side < 0 else ID)
            wheelrot = rz if side < 0 else rn
            put('3482', 'light grey', (90*side, -14, z), wheelrot)
            put('3483', 'rubber black', (90*side, -14, z), wheelrot)
        put('3666', 'white', (70*side, -40, 180), rz)
        put('3010p04', 'white', (70*side, -48, 0), rz if side < 0 else rn)
        put('3957a', 'black', (70*side, -56, 30))
    put('3034', 'white', (0, -32, 120))

    # The broad inverted windscreen doubles as the cockpit floor.
    put('4228', 'trans dark blue', (0, -48, -30))
    for x in (-50, 50):
        put('3010', 'trans dark blue', (x, -80, -20), rz)
    put('3939', 'trans dark blue', (0, -80, -70))
    put('3939', 'trans dark blue', (0, -104, -30))

    for x in (-50, 50):
        put('3710', 'white', (x, -56, -40), rz)
    put('3666', 'white', (0, -56, -110))
    put('3829c01', 'light grey', (0, -16, -30))

    # Fixed laboratory floor replaces the turntable and its supporting legs.
    put('3036', 'blue', (0, -40, 160), rz)
    put('3010', 'blue', (0, -64, 90))
    for side in (-1, 1):
        x = side*50
        side_rot = rz if side < 0 else rn
        put('3009', 'blue', (x, -64, 140), rz)
        put('3004', 'blue', (side*30, -64, 220), rz)
        put('3005', 'blue', (x, -88, 90))
        lamp = put('4070', 'light grey', (x, -88, 110), side_rot)
        model.attach('6141', color='trans red', to=lamp.open[0], by=('tube', 0))
        put('3004', 'blue', (x, -112, 100), rz)
        put('3660b', 'blue', (side*30, -88, 220), side_rot)
        put('3039p34', 'blue', (x, -112, 220), rn if side < 0 else rz)
        put('3004p90', 'blue', (x, -136, 100), side_rot)
        put('3004p20', 'blue', (x, -136, 220), side_rot)
        window = put('4033', 'blue', (x, -136, 160), side_rot)
        model.attach('3855b', color='trans yellow', to=window.hinge[0], by=('hinge', 0), orient=side_rot)
    window = put('4033', 'blue', (0, -136, 90))
    model.attach('3855b', color='trans yellow', to=window.hinge[0], by=('hinge', 0), orient=ID)
    put('3036', 'trans yellow', (0, -144, 160), rz)

    # Original nine-piece radar frame, now directly on the fixed roof.
    upright = Pose(rot=(0,1,0, 1,0,0, 0,0,-1))
    dishrot = Pose(rot=(0,1,0, 0,0,-1, -1,0,0))
    for z in (110, 210):
        put('4070', 'light grey', (-10, -168, z), rz)
        put('3710', 'light grey', (-24, -188, z), upright)
    put('3666', 'light grey', (-16, -218, 160), dishrot)
    for z in (110, 210):
        put('3960', 'light grey', (-8, -218, z), dishrot)
        put('3062b', 'trans green', (8, -218, z), dishrot)
    # Rear exhaust cones on simple brackets instead of hinged pods.
    bracketrot = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    conerot = Pose(rot=(0,0,1, 1,0,0, 0,1,0))
    for side in (-1, 1):
        put('3023b', 'white', (70*side, -48, 220), rz)
        put('3956', 'white', (80*side, -28, 240), bracketrot)
        put('3943b', 'black', (80*side, -28, 248), conerot)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
