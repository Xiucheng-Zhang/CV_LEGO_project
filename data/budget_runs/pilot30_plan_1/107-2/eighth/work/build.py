from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_mail_truck')
    # Truck runs along Z, with the hood at negative Z.
    along = spin(UP, 90)
    chassis = model.add('3034', pose=along, color='black')
    for z in (-60, 80):
        axle = model.attach('4600', to=chassis.hole.near((-10, 8, z - 10)),
                            by=('stud', 0), orient=ID, color='light grey')
        for i in range(2):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            # This legacy tyre shares the rim's origin; its labelled fixed
            # connector is offset from the geometry's actual seating position.
            model.add('4084', pose=rim.pose, color='black')
    hood = model.attach('3002', to=chassis.stud.near((10, 0, -70)),
                        by=('hole', 0), orient=along, color='red')
    model.attach('3004', to=hood.stud.near((-10, -24, -50)),
                 by=('hole', 0), orient=ID, color='white')
    # Eight-stud cargo block, two studs wide, extending behind the cab.
    for x in (-10, 10):
        lower = model.attach('3008', to=chassis.stud.near((x, 0, -10)),
                             by=('hole', 0), orient=along, color='white')
        model.attach('3008', to=lower.stud[0], by=('hole', 0),
                     orient=along, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
