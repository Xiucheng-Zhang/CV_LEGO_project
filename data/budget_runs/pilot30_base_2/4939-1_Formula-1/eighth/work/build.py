"""A seventeen-piece yellow Formula 1 car using the original inventory."""
from brickagent import Assembly, ID, UP, spin, check


def build():
    model = Assembly('Formula 1 — compact')
    lengthwise = spin(UP, 90)
    chassis = model.add('2445', pose=lengthwise, color='dark bluish grey')
    for z in (-60, 60):
        for side in (-1, 1):
            rotation = spin(UP, 90 * side)
            # Both studs connect beneath the narrow central chassis.
            mount = model.attach('2458', to=chassis.hole.near((10*side, 8, z-10*side)),
                                 by=('stud', 0), orient=rotation,
                                 color='light bluish grey')
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0),
                               orient=spin(UP, 90 * side + 180), slide=9,
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')
    body = model.attach('3034', to=chassis.stud.near((-10, 0, -50)),
                        by=('hole', 1), orient=lengthwise, color='yellow')
    front_wing = model.attach('3666', to=chassis.stud.near((-10, 0, -110)),
                              by=('hole', 2), orient=ID, color='yellow')
    model.attach('3298', to=front_wing.stud[2],
                 by=('hole', 0), orient=ID, color='yellow')
    model.attach('3666', to=body.stud.near((-10, -8, 90)),
                 by=('hole', 2), orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
