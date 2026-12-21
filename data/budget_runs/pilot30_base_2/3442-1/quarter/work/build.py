from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly('Highway tractor')
    # Long chassis rails retain the original tractor's exposed rear frame.
    rails = [truck.add('2465', pose=move(x, 8, 120) @ spin(UP, 90), color='light grey')
             for x in (-10, 10)]
    for z in (-20, 260):
        axle = truck.attach('6157', to=rails[0].hole.near((-10, 32, z-10)),
                            by=('stud', 0), orient=ID, color='black')
        for side in range(2):
            rim = truck.attach('6014a', to=axle.hinge[side], by=('hinge', 0), color='white')
            truck.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')
    floor = truck.attach('3032', to=rails[0].stud.near((-10, 8, 50)),
                         by=('hole', 10), orient=spin(UP, 90), color='black')
    for part, x in [('3188', -30), ('3189', 30)]:
        truck.attach(part, to=floor.stud.near((x, 0, 30)),
                     by=('hole', 0), orient=ID, color='red')
    nose = truck.attach('3010', to=floor.stud.near((-30, 0, 10)),
                        by=('hole', 0), orient=ID, color='red')
    hood = truck.attach('4858', to=nose.stud[0], by=('hole', 2), orient=ID, color='black')
    truck.attach('2437', to=hood.stud[0], by=('hole', 0), orient=ID, color='trans light blue')
    side_walls = []
    for x in (-30, 30):
        lower = truck.attach('3010', to=floor.stud.near((x, 0, 90)),
                             by=('hole', 0), orient=spin(UP, 90), color='red')
        upper = truck.attach('3010', to=lower.stud[0], by=('hole', 0),
                             orient=spin(UP, 90), color='red')
        side_walls.append(upper)
    back = truck.attach('4215b', to=side_walls[0].stud[3], by=('hole', 0), orient=ID, color='black')
    hinge = truck.attach('4315', to=back.open[0], by=('hole', 0), orient=ID, color='black')
    truck.attach('4474', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='black')
    model = Assembly('model')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
