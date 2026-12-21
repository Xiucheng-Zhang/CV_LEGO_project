from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_semi_truck')
    chassis = model.add('2456', pose=spin(UP, 90), color='black')
    for z in (-60, 40):
        stud_index = 1 if z == -60 else 0
        seat_z = z + 10 if z == -60 else z - 10
        axle = model.attach('6157', to=chassis.hole.near((-10, 24, seat_z)),
                            by=('stud', stud_index), orient=ID, color='black')
        for side in (0, 1):
            model.attach('6014a', to=axle.hinge[side], by=('hinge', 0), color='white')
    sides = []
    for x in (-10, 10):
        sides.append(model.attach('3010', to=chassis.stud.near((x, 0, -50)),
                                  by=('hole', 0), orient=spin(UP, 90), color='red'))
    hood = model.attach('4858', to=sides[0].stud[0],
                        by=('hole', 0), orient=ID, color='black')
    glass = model.attach('2437', to=hood.stud[0],
                         by=('hole', 0), orient=ID, color='trans light blue')
    model.attach('4215b', to=chassis.stud.near((-10, 0, 30)),
                 by=('hole', 1), orient=ID, color='black')
    model.attach('3031', to=glass.open[0], by=('hole', 0), orient=ID, color='black')
    scene = Assembly('reduced_semi_truck')
    scene.add(model, pose=spin(UP, -60))
    return scene


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
