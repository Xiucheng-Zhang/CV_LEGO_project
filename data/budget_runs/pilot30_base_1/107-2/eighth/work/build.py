from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_mail_truck')
    chassis = model.add('3034', color='black', pose=spin(UP, 90))
    for z in (-60, 80):
        axle = model.attach('4600', to=chassis.hole.near((-10, 8, z - 10)),
                            by=('stud', 0), orient=ID, color='light grey')
        for i in (0, 1):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            # This tyre and rim share the same native center, as in the original.
            model.add('4084', pose=rim.pose, color='black')
    hood = model.attach('3002', to=chassis.stud.near((-10, 0, -70)),
                        by=('hole', 1), orient=spin(UP, 90), color='red')
    glass = model.attach('3823', to=hood.stud.near((-10, -24, -70)),
                         by=('hole', 2), orient=ID, color='trans clear')
    model.attach('3010', to=glass.open[0], by=('hole', 0), orient=ID, color='white')
    bracket = model.attach('4070', to=hood.stud.near((10, -24, -30)),
                           by=('hole', 1), orient=spin(UP, 90), color='black')
    # Two large plates form the tall sides of the cargo box.
    side_orientation = spin(UP, 90) @ spin((1, 0, 0), 90)
    model.attach('3029', to=bracket.open[0], by=('hole', 0),
                 orient=side_orientation, color='white')
    model.attach('3029', to=bracket.hole[0], by=('stud', 0),
                 orient=side_orientation, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
