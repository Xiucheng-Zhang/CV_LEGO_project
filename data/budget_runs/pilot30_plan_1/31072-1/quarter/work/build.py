"""A 28-piece open-wheel racer using only the original inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('reduced_racer')
    quarter = spin(UP, 90)
    chassis = model.add(
        '4282', pose=quarter, color='light bluish grey')

    # Two axle bearings also support the rear body and elevated wing.
    bearings = []
    for z in (-70, 110):
        bearing = model.attach('3700', to=chassis.stud.near((-10, 0, z-10)),
                               by=('hole', 2), orient=quarter, color='dark bluish grey')
        bearings.append(bearing)
        axle = model.attach('44294', to=bearing.socket[0], by=('axle', 0),
                            orient=ID, slide=10, color='light bluish grey')
        for side in (-1, 1):
            rim = model.attach('55982', to=axle.axle[0], by=('cross', 0),
                               orient=spin(UP, 90*side), slide=-50*side,
                               color='white')
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Seat the nose by its low front edge, leaving the taper unobstructed.
    front_wing = model.attach('3666', to=chassis.stud.near((-10, 0, -150)),
                              by=('hole', 2), orient=ID, color='bright light orange')
    nose = model.attach('93589', to=front_wing.stud[2],
                        by=('hole', 7), orient=ID, color='white')
    for index, hole in ((0, 1), (1, 0)):
        model.attach('85984', to=nose.stud[index], by=('hole', hole),
                     orient=ID, color='dark azure')

    # The crosswise floor joins both turquoise pods to the central chassis.
    floor = model.attach('3795', to=chassis.stud.near((-10, 0, 10)),
                         by=('hole', 4), orient=ID, color='bright light orange')
    for x in (-50, 50):
        model.attach('61678', to=floor.stud.near((x, -8, 30)),
                     by=('hole', 4), orient=spin(UP, 180), color='dark azure')
    mount = model.attach('15573', to=floor.stud.near((-10, -8, 10)),
                         by=('hole', 0), orient=ID, color='light bluish grey')
    # Pull the bar upward and the wheel backward for clearance above the mount.
    column = model.attach('4697b', to=mount.clip[0], by=('bar', 2),
                          orient=ID, slide=6, color='light bluish grey')
    model.attach('30663', to=column.bar[1], by=('clip', 0),
                 orient=spin((1, 0, 0), 90), slide=-6, color='black')

    cowling = model.attach('47759', to=bearings[1].open.near((-10, -24, 100)),
                           by=('hole', 3), orient=ID, color='white')
    model.attach('50943', to=cowling.stud[0], by=('hole', 1), orient=ID,
                 color='pearl silver')
    wing_pedestal = model.attach('3004', to=bearings[1].open.near((-10, -24, 120)),
                                 by=('hole', 0), orient=ID, color='white')
    rear_wing = model.attach('3795', to=wing_pedestal.stud[0], by=('hole', 4),
                             orient=ID, color='bright light orange')
    model.attach('3710', to=rear_wing.stud[2], by=('hole', 0), orient=ID, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
