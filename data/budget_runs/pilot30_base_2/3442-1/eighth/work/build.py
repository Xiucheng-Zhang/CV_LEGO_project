from brickagent import Assembly, ID, UP, spin


def build():
    truck = Assembly('compact semi truck')
    front = truck.add('6157', color='black')
    # One long black brick ties the two axles into a rigid chassis.
    chassis = truck.attach('2456', to=front.stud[2], by=('hole', 0),
                           orient=spin(UP, 90), color='black')
    rear = truck.attach('6157', to=chassis.hole[10], by=('stud', 2),
                        orient=ID, color='black')
    for axle in (front, rear):
        for side in range(2):
            rim = truck.attach('6014a', to=axle.hinge[side],
                               by=('hinge', 0), color='white')
            truck.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')
    cab = truck.attach('3010', to=chassis.stud[4], by=('hole', 2),
                       orient=ID, color='red')
    truck.attach('4858', to=cab.stud[1], by=('hole', 3),
                         orient=ID, color='black')
    model = Assembly('model')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
