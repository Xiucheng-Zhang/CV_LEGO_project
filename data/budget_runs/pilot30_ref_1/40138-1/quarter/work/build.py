"""A compact three-car Christmas train, using only the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def wheels(a, z):
    # Seat each rim on the axle bar with clearance inside the mudguard.
    holder = a.add('4600', pose=move(0, 16, z), color='black')
    for i in range(2):
        a.attach('93595', to=holder.bar[i], by=('clip', 0), orient=spin(UP, -90 if i == 0 else 90), slide=2 if i == 0 else -2, color='black')


def engine():
    a = Assembly('locomotive')
    a.add('3795', pose=spin(UP, 90), color='white')
    for z in (-40, 40):
        a.add('60212', pose=move(0, 0, z), color='red')
        wheels(a, z)
    a.add('3031', pose=move(0, -8, -20), color='red')
    for x in (-30, 30):
        a.add('60592c01', pose=move(x, -48, 40) @ spin(UP, 90), color='red')
    for x, angle in ((-20, -90), (20, 90)):
        a.add('88930', pose=move(x, -48, 40) @ spin(UP, angle), color='dark green')
    a.add('3023b', pose=move(0, -16, 10), color='red')
    bracket = a.add('99207', pose=move(0, -24, 10), color='black')
    boiler = a.attach('6143', to=bracket.open[0], by=('hole', 1), orient=spin((1, 0, 0), 90), color='red')
    boiler = a.attach('6143', to=boiler.stud[0], by=('hole', 0), orient=spin((1, 0, 0), 90), color='red')
    # The bracket shares the boiler's front row and carries the chimney.
    stack = a.attach('99780', to=boiler.stud[1], by=('hole', 1), orient=spin((1, 0, 0), 90) @ spin(UP, 180), color='red')
    nose = a.attach('18674', to=stack.stud[1], by=('hole', 1), orient=spin((1, 0, 0), 90), color='white')
    a.attach('4740', to=nose.open[0], by=('tube', 0), color='pearl gold')
    top = a.attach('15573', to=stack.open[0], by=('hole', 2), orient=ID, color='red')
    a.attach('3062b', to=top.open[0], by=('tube', 0), color='red')
    coupling = a.add('63082', pose=move(0, -8, 40) @ spin(UP, 180), color='black')
    return a, coupling.ball[0]


def tender():
    a = Assembly('sweet_wagon')
    a.add('3795', pose=spin(UP, 90), color='red')
    a.add('60212', color='red')
    wheels(a, 0)
    for x in (-30, 30):
        a.add('6191', pose=move(x, -32, 0) @ spin(UP, -90 if x < 0 else 90), color='dark green')
    front = a.add('3184', pose=move(0, -8, -50), color='black')
    rear = a.add('63082', pose=move(0, -8, 40) @ spin(UP, 180), color='black')
    return a, front.ball[0], rear.ball[0]


def carriage():
    a = Assembly('passenger_carriage')
    a.add('3795', pose=spin(UP, 90), color='white')
    for z in (-20, 20):
        a.add('60212', pose=move(0, 0, z), color='red')
        wheels(a, z)
        for x in (-30, 30):
            a.add('60592c01', pose=move(x, -48, z) @ spin(UP, 90), color='red')
    a.add('3031', pose=move(0, -56, 0), color='red')
    a.add('3633', pose=move(0, -24, 50), color='pearl gold')
    for z in (-20, 20):
        for x, angle in ((-20, -90), (20, 90)):
            a.add('15068', pose=move(x, -56, z) @ spin(UP, angle), color='dark green')
    front = a.add('3184', pose=move(0, -8, -50), color='black')
    return a, front.ball[0]


def build():
    model = Assembly('Christmas_train')
    loco, back = engine()
    placed = model.add(loco)
    wagon, front, back2 = tender()
    middle = model.attach(wagon, to=placed.connector(back), by=front, orient=spin(UP, -15))
    coach, front2 = carriage()
    model.attach(coach, to=middle.connector(back2), by=front2, orient=spin(UP, -30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
