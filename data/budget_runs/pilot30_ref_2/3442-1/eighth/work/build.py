from brickagent import Assembly, ID, move, spin


def build():
    # A narrow frame carries four bare rims, saving the four tyre pieces.
    truck = Assembly('truck')
    along = spin((0, 1, 0), 90)
    chassis = truck.add('2465', color='light grey', pose=move(10, 0, -60) @ along)
    for z in (-150, 70):
        axle = truck.attach('6157', to=chassis.hole.near((10, 24, z)), by=('stud', 2), orient=ID, color='black')
        for side in range(2):
            truck.attach('6014a', to=axle.hinge[side], by=('hinge', 0), color='white')
    # Long red sills preserve the lower body's colour and side profile.
    front = truck.attach('3010', to=chassis.stud.near((10, 0, -110)), by=('hole', 3), orient=along, color='red')
    rear = truck.attach('3010', to=chassis.stud.near((10, 0, 30)), by=('hole', 0), orient=along, color='red')
    truck.attach('2437', to=front.stud[3], by=('hole', 2), orient=ID, color='trans light blue')
    # The tall panel and broad roof stand in for the sleeper compartment.
    sleeper = truck.attach('4215b', to=rear.stud[0], by=('hole', 0), orient=along, color='black')
    truck.attach('3032', to=sleeper.open[0], by=('hole', 2), orient=along, color='black')
    truck.attach('4858', to=chassis.stud.near((10, 0, -170)), by=('hole', 6), orient=ID, color='black')
    model = Assembly('simplified truck')
    model.add(truck, pose=spin((0, 1, 0), 60))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
