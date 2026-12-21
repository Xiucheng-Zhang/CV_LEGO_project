"""A compact Christmas train, reduced to twenty-seven original pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Christmas train')
    turn = spin(UP, 90)
    # A single long underframe rigidly couples the three small cars.
    chassis = model.add('3034', color='white', pose=move(0, 8, 0) @ turn)
    engine = model.add('3031', color='red', pose=move(0, 0, -80))
    coach = model.add('3031', color='red', pose=move(0, 0, 80))
    tender = model.add('3020', color='red')
    for z in (-80, 0, 80):
        axle = model.add('4600', color='black', pose=move(0, 16, z))
        for i in range(2):
            model.attach('93595', to=axle.hinge[i], by=('hinge', 0), color='black')
    # Two glazed sides and one broad curved roof on each enclosed cab.
    for base, z in ((engine, -60), (coach, 80)):
        for x in (-30, 30):
            model.add('60592c01', color='red', pose=move(x, -48, z) @ turn)
        model.add('88930', color='dark green', pose=move(0, -48, z))
    # The low green tender separates the two taller cars.
    for z in (-10, 10):
        model.add('6191', color='dark green', pose=move(0, -32, z))
    model.attach('3633', to=coach.stud.near((-30, 0, 110)), by=('hole', 4), orient=ID, color='pearl gold')
    # Boiler, chimney and the conspicuous circular gold smokebox door.
    front = model.attach('99207', to=engine.stud.near((-10, 0, -110)), by=('hole', 0), orient=ID, color='black')
    boiler = model.attach('3003', to=front.stud[0], by=('hole', 0), orient=ID, color='red')
    model.attach('3062b', to=boiler.stud[0], by=('tube', 0), orient=ID, color='red')
    face = model.attach('18674', to=front.open[0], by=('hole', 1), orient=spin((1, 0, 0), 90), color='white')
    model.attach('4740', to=face.open[0], by=('tube', 0), color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
