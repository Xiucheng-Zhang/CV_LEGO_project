from brickagent import Assembly, ID, UP, spin, check


def build():
    model = Assembly('miniature_clock_building')
    base = model.add('3036', color='black', pose=spin(UP, 90))
    front = model.attach('15332', to=base.stud.near((-30, 0, 10)),
                         by=('hole', 0), orient=ID, color='white')
    for x in (-30, 10):
        lower = model.attach('3004', to=base.stud.near((x, 0, 50)),
                             by=('hole', 0), orient=ID, color='tan')
        model.attach('3004', to=lower.stud[0], by=('hole', 0), orient=ID, color='tan')
    roofs = []
    for index in (0, 2):
        roofs.append(model.attach('3021', to=front.open[index], by=('hole', 1),
                                  orient=spin(UP, 90), color='white'))
    tower = model.attach('3003', to=roofs[0].stud.near((-10, -56, 30)),
                         by=('hole', 0), orient=ID, color='tan')
    clock_mount = model.attach('11211', to=tower.stud[0], by=('hole', 0),
                               orient=ID, color='tan')
    model.attach('4150p03', to=clock_mount.open[0], by=('hole', 1), color='white')
    model.attach('30367b', to=clock_mount.stud[0], by=('hole', 0),
                 orient=ID, color='light bluish grey')
    for roof, x in zip(roofs, (-30, 30)):
        for z in (30, 50):
            model.attach('54200', to=roof.stud.near((x, -56, z)), by=('hole', 0),
                         orient=spin(UP, -90 if x < 0 else 90), color='sand green')
    for x in (-30, 30):
        model.attach('33320', to=base.stud.near((x, 0, -10)),
                     by=('hole', 0), orient=ID, color='dark bluish grey')
    model.attach('64644', to=base.stud.near((-50, 0, -70)),
                 by=('tube', 0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
