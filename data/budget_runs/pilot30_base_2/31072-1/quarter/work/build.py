"""A 28-piece open-wheel racer, using only the original set's inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Reduced Extreme Engines')
    turn = spin(UP, 90)
    base = model.add('4282', color='light bluish grey', pose=turn)

    # Each axle needs only one bearing brick; the long plate ties both together.
    for x, z in [(-10, -80), (10, 140)]:
        bearing = model.add('3700', color='dark bluish grey',
                            pose=move(x, -24, z) @ turn)
        axle = model.attach('44294', to=bearing.socket[0], by=('axle', 0),
                            orient=ID, slide=-x, color='light bluish grey')
        for side in [-1, 1]:
            rim = model.attach('55982', to=axle.axle[0], by=('cross', 0),
                               orient=spin(UP, 90 * side), slide=-50 * side,
                               color='white')
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')

    # Broad front wing and the original single-piece tapered nose.
    model.add('3795', color='bright light orange', pose=move(0, 8, -140))
    model.add('93589', color='white', pose=move(0, -32, -120))
    model.add('24299', color='dark azure', pose=move(-40, 0, -140) @ turn)
    model.add('24307', color='dark azure', pose=move(40, 0, -140) @ spin(UP, -90))

    # Side-mounted curved panels give the body its blue flanks.
    for side in [-1, 1]:
        model.add('99780', color='white',
                  pose=move(side * 10, -8, 40) @ spin(UP, side * 90))
        panel_rotation = Pose(rot=(0, -side, 0, side, 0, 0, 0, 0, 1))
        model.add('61678', color='dark azure',
                  pose=move(side * 48, -10, 60) @ panel_rotation)

    dashboard = model.add('30350b', color='white', pose=move(0, -32, -50))
    tilt = Pose(rot=(0, 0, -1, -0.9659258262890683, -0.25881904510252074, 0,
                     -0.25881904510252074, 0.9659258262890683, 0))
    column = model.attach('4697b', to=dashboard.clip[1], by=('bar', 0),
                          orient=tilt, slide=-1.499, color='light bluish grey')
    model.attach('30663', to=column.bar[2], by=('clip', 0),
                 orient=spin((1, 0, 0), -75), slide=-5.25, color='black')

    # One raised bracket supports the air scoop and the rear wing.
    model.add('11215', color='white', pose=move(0, -32, 110))
    model.add('50943', color='pearl silver', pose=move(0, -64, 120))
    model.add('47759', color='white', pose=move(0, -56, 150) @ spin(UP, 180))
    model.add('3710', color='white', pose=move(0, -64, 150))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
