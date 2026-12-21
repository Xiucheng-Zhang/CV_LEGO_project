from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly('truck')
    # One longitudinal beam ties together all three complete wheel sets.
    rail = truck.add('2465', color='light grey', pose=move(-10, -16, 20) @ spin(UP, 90))
    for z in (-100, 100, 160):
        axle = truck.add('6157', color='black', pose=move(0, 0, z))
        for i in range(2):
            rim = truck.attach('6014a', to=axle.hinge[i], by=('hinge', 0), color='white')
            truck.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')
    floor = truck.add('3032', color='black', pose=move(0, -24, 20) @ spin(UP, 90))
    # Tall red doors preserve the cab's color with just two pieces.
    truck.add('3188', color='red', pose=move(-30, -72, 10))
    truck.add('3189', color='red', pose=move(30, -72, 10))
    hood = truck.add('4858', color='black', pose=move(0, -40, -50))
    truck.add('2437', color='trans light blue', pose=move(0, -72, -30))
    rear_sill = truck.add('3010', color='red', pose=move(0, -48, 70))
    rear = truck.attach('4215b', to=rear_sill.stud[0], by=('hole', 0), orient=ID, color='black')
    hinge = truck.add('4315', color='black', pose=move(0, -128, 70))
    truck.attach('4474', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='black')
    model = Assembly('reduced_truck')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
