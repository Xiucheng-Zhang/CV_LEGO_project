from brickagent import Assembly, ID, UP, at, spin


def build():
    truck = Assembly('simplified tractor truck')
    chassis = truck.add('2465', color='light grey', pose=at(x=-0.5) @ spin(UP, 90))
    axle = truck.attach('6157', to=chassis.hole.near((-10, 24, -130)),
                        by=('stud', 0), orient=ID, color='black')
    for side in range(2):
        rim = truck.attach('6014a', to=axle.hinge[side], by=('hinge', 0), color='white')
        truck.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')
    truck.attach('3001', to=chassis.hole.near((-10, 24, 110)),
                 by=('stud', 3), orient=spin(UP, 90), color='black')
    front = truck.attach('3189', to=chassis.stud.near((-10, 0, -70)),
                         by=('hole', 0), orient=ID, color='red')
    rear = truck.attach('3188', to=chassis.stud.near((-10, 0, 50)),
                        by=('hole', 0), orient=spin(UP, 180), color='red')
    truck.attach('2437', to=front.stud[0], by=('hole', 1), orient=ID,
                 color='trans light blue')
    back = truck.attach('4215b', to=rear.stud[0], by=('hole', 1), orient=ID, color='black')
    hinge = truck.attach('4315', to=back.open[0], by=('hole', 0), orient=ID, color='black')
    truck.attach('4474', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='black')
    model = Assembly('reduced LEGOLAND truck')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
