from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Bakery with terrace')
    base = model.add('3035', color='black')
    quarter = spin(UP, 90)
    supports = []
    for x in (-70, 70):
        supports.append(model.attach('98283', to=base.stud.near((x, 0, 10)),
                                     by=('hole', 0), orient=quarter, color='sand green'))
    floor = model.attach('3034', to=supports[0].stud[0], by=('hole', 0),
                         orient=ID, color='white')
    sign = model.attach('11211', to=floor.stud.near((-10, -32, 10)),
                        by=('hole', 0), orient=ID, color='tan')
    # Turn the croissant into an upright sign on the facade.
    signboard = model.attach('15573', to=sign.open[0], by=('hole', 0),
                             orient=spin((1, 0, 0), 90), color='tan')
    model.attach('33125', to=signboard.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='dark orange')
    for story in range(2):
        piers = []
        for x in (-70, -30, 30, 70):
            piers.append(model.attach('4216', to=floor.stud.near((x, 0, 10)),
                                      by=('hole', 0), orient=quarter, color='sand blue'))
        if story == 0:
            floor = model.attach('3034', to=piers[0].stud[0], by=('hole', 0),
                                 orient=ID, color='white')
        else:
            roof = model.attach('3035', to=piers[0].stud[0], by=('hole', 1),
                                orient=ID, color='black')
    # Two pairs of sloping roof sections at opposite ends.
    for x, angle, z in ((-50, 270, 30), (-30, 90, 10),
                        (30, 270, 30), (50, 90, 10)):
        model.attach('85984', to=roof.stud.near((x, 0, z)),
                     by=('hole', 0), orient=spin(UP, angle), color='black')
    grass = model.attach('3460', to=base.stud.near((-70, 0, -30)),
                         by=('hole', 0), orient=ID, color='green')
    pole = model.attach('64644', to=grass.stud.near((-50, 0, -30)),
                        by=('tube', 0), orient=ID, color='tan')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='dark tan')
    for x in (-70,):
        model.attach('98138', to=grass.stud.near((x, 0, -30)),
                     by=('tube', 0), orient=ID, color='dark red')
    model.attach('59900', to=grass.stud.near((50, 0, -30)),
                 by=('tube', 0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
