"""A reduced open-wheel racer made exclusively from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    model = Assembly('reduced_racer')

    def put(stem, color, xyz, rot=ID):
        return model.add(stem, color=color, pose=move(*xyz) @ rot)

    def mat(values):
        return Pose(rot=tuple(values))

    white, grey, dark = 'white', 'light bluish grey', 'dark bluish grey'
    blue, orange = 'dark azure', 'bright light orange'
    rz = mat((0, 0, 1, 0, 1, 0, -1, 0, 0))
    lz = mat((0, 0, -1, 0, 1, 0, 1, 0, 0))
    back = spin(UP, 180)
    chassis = put('4282', grey, (0, 0, 0), rz)

    # Longitudinal Technic bearings and the original wheel spacing.
    put('3700', dark, (-10, -24, -80), lz)
    rear = put('3701', dark, (-10, -24, 140), rz)
    for z in (-80, 160):
        axle = put('44294', grey, (0, -14, z))
        for side in (-1, 1):
            orientation = rz if side < 0 else lz
            put('3713', grey, (side * 30, -14, z), orientation)
            rim = put('55982', white, (side * 60, -14, z), orientation)
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Low orange front wing, white tapered nose and blue wing tips.
    put('3710', white, (0, -8, -130))
    put('43723', orange, (-30, -8, -160), rz)
    put('43722', orange, (30, -8, -160), lz)
    put('3004', white, (0, -24, -110))
    nose_base = put('11215', white, (0, -32, -50), back)
    nose = put('93589', white, (0, -40, -120))
    bonnet = put('30350b', white, (0, -40, -50))
    # Tips bridge the orange crossbar and nose's outer studs.
    put('24299', blue, (-40, -24, -140), lz)
    put('24307', blue, (40, -24, -140), rz)

    # Cockpit control, inclined towards the driver.
    t_rot = mat((0, 0, -1, -0.9659258262890683, -0.25881904510252074, 0,
                 -0.25881904510252074, 0.9659258262890683, 0))
    column = put('4697b', grey, (0, -38, -10), t_rot)
    wheel_rot = mat((1, 0, 0, 0, 0.25881904510252074, 0.9659258262890683,
                    0, -0.9659258262890683, 0.25881904510252074))
    model.attach('30663', to=column.bar[2], by=('clip', 0), orient=wheel_rot,
                 slide=-5.25, color='black')

    # Each pod uses one bracket and one orange backing panel.
    for z in (70, 90):
        put('3004', white, (0, -24, z))
    for side in (-1, 1):
        put('44728', 'black', (side * 10, -32, 80), rz if side < 0 else lz)
        panel_rot = mat((0, -side, 0, 0, 0, side, -1, 0, 0))
        put('3795', orange, (side * 32, -12, 60), panel_rot)
        grille_rot = mat((0, -side, 0, side, 0, 0, 0, 0, 1))
        put('2877', white, (side * 56, -12, 30), grille_rot)
        curve_rot = mat((0, -side, 0, -side, 0, 0, 0, 0, -1))
        for y in (-22, -2):
            put('61678', blue, (side * 56, y, 80), curve_rot)

    # Engine block, air scoop and a visible pair of circular outlets.
    put('3023b', white, (0, -40, 90))
    engine = put('99206', white, (0, -56, 90))
    model.attach('50943', to=engine.stud[0], by=('hole', 0), orient=ID,
                 color='pearl silver')
    for stud in engine.open:
        model.attach('6141', to=stud, by=('tube', 0), color='pearl silver')

    # Upright rear wing: a clipped centre panel carries a broad crossbar.
    put('3023b', white, (0, -32, 150))
    put('48336', white, (0, -40, 150), back)
    upright = mat((0, 0, 1, 1, 0, 0, 0, 1, 0))
    facing_front = mat((1, 0, 0, 0, 0, -1, 0, 1, 0))
    put('92280', white, (10, -48, 176), upright)
    put('99206', white, (-10, -68, 176), upright)
    put('3666', orange, (0, -78, 168), facing_front)
    put('15068', white, (0, -88, 168), facing_front)
    for side in (-1, 1):
        put('11477', orange, (side * 30, -88, 168), facing_front)
        put('3023b', blue, (side * 50, -88, 160), upright)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
