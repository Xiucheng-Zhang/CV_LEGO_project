from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Extreme Engines — reduced')
    turn = spin(UP, 90)
    chassis = model.add('4282', color='light bluish grey', pose=turn)

    # One Technic bearing and one continuous axle per wheel pair.
    bearings = []
    for z in (-80, 140):
        bearing = model.attach('3700', to=chassis.stud.near((-10, 0, z - 10)),
                               by=('hole', 2), orient=turn, color='dark bluish grey')
        bearings.append(bearing)
        axle = model.attach('44294', to=bearing.socket[0], by=('axle', 0),
                            orient=ID, slide=10, color='light bluish grey')
        for side in (-1, 1):
            rim = model.attach('55982', to=axle.axle[0], by=('cross', 0),
                               orient=spin(UP, 90 * side), slide=-50 * side,
                               color='white')
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    nose_mount = model.attach('99206', to=bearings[0].open[0],
                              by=('hole', 3), orient=spin(UP, 180), color='white')
    nose = model.attach('93589', to=nose_mount.stud.near((-10, -32, -90)),
                        by=('hole', 0), orient=ID, color='white')
    model.attach('30663', to=nose_mount.open[0], by=('tube', 0), color='black')
    model.attach('24299', to=nose.stud[0], by=('hole', 0),
                 orient=turn, color='dark azure')
    model.attach('24307', to=nose.stud[1], by=('hole', 0),
                 orient=spin(UP, -90), color='dark azure')

    floor = model.attach('3795', to=chassis.stud.near((-10, 0, 10)),
                         by=('hole', 4), orient=ID, color='bright light orange')
    for x in (-50, 50):
        model.attach('61678', to=floor.stud.near((x, -8, 10)),
                     by=('hole', 2), orient=ID, color='dark azure')

    raised = model.attach('11215', to=chassis.stud.near((-10, 0, 50)),
                          by=('hole', 4), orient=ID, color='white')
    cowling = model.attach('47759', to=raised.stud.near((-10, -32, 110)),
                           by=('hole', 4), orient=spin(UP, 180), color='white')
    model.attach('50943', to=cowling.stud[1], by=('hole', 1),
                 orient=ID, color='pearl silver')
    pillar = model.attach('3004', to=bearings[1].open.near((-10, -24, 150)),
                          by=('hole', 0), orient=ID, color='white')
    rear = model.attach('3795', to=pillar.stud[0], by=('hole', 4),
                        orient=ID, color='bright light orange')
    model.attach('24299', to=rear.stud[0], by=('hole', 1),
                 orient=turn, color='dark azure')
    model.attach('24307', to=rear.stud[-2], by=('hole', 1),
                 orient=spin(UP, -90), color='dark azure')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
