"""A thirteen-piece miniature of the three-axle Shell tanker."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_tanker')
    longways = spin(UP, 90)
    chassis = model.add('3832', color='black', pose=longways)
    # Three complete wheel/axle units support the long chassis.
    for z in (-80, 0, 80):
        model.attach('122c01', to=chassis.hole.near((-10, 8, z-10)),
                     by=('stud', 0), orient=ID, color='black')
    cab = model.attach('4211', to=chassis.stud.near((-10, 0, -90)),
                       by=('hole', 3), orient=ID, color='red')
    glass = model.attach('3823', to=cab.stud[0], by=('hole', 0),
                         orient=ID, color='trans clear')
    model.attach('4213', to=glass.open[0], by=('hole', 0),
                 orient=ID, color='white')
    # A transverse yellow saddle supports both long sides of the tank.
    base = model.attach('3020', to=chassis.stud.near((-10, 0, 50)),
                        by=('hole', 2), orient=ID, color='yellow')
    walls = []
    for x in (-30, 30):
        walls.append(model.attach('3009', to=base.stud.near((x, -8, 50)),
                                  by=('hole', 2), orient=longways, color='white'))
    shoulders = []
    for wall, angle, hole in ((walls[0], -90, 6), (walls[1], 90, 0)):
        shoulders.append(model.attach('3037', to=wall.stud.near((0, -32, 30)),
                                      by=('hole', hole), orient=spin(UP, angle),
                                      color='white'))
    model.attach('4032a', to=shoulders[0].stud.near((-10, -56, 50)),
                 by=('hole', 0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
