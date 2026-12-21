"""A compact three-car Christmas train, using 53 original pieces."""
from brickagent import Assembly, ID, UP, move, spin

R = spin(UP, 90)
BACK = spin(UP, 180)
BOILER = spin((1, 0, 0), 90)


def wheels(model, z):
    axle = model.add('4600', color='black', pose=move(0, 8, z))
    for side in range(2):
        model.attach('93595', color='black', to=axle.hinge[side], by=('hinge', 0), yaw=90)


def build():
    engine = Assembly('locomotive')
    engine.add('3795', color='red', pose=R)
    engine.add('3020', color='red', pose=move(0, -8, 40))
    for z in (-40, 40):
        wheels(engine, z)
    rear = engine.add('63082', color='black', pose=move(0, -16, 40) @ BACK)
    for x in (-30, 30):
        engine.add('60592c01', color='red', pose=move(x, -56, 40) @ R)
    for x, angle in ((-20, -90), (20, 90)):
        engine.add('15068', color='dark green', pose=move(x, -56, 40) @ spin(UP, angle))
    cradle = engine.add('99207', color='black', pose=move(0, -8, 10))
    barrel = engine.attach('6143', color='red', to=cradle.open[0], by=('hole', 0), orient=BOILER)
    barrel = engine.attach('6143', color='red', to=barrel.stud[0], by=('hole', 0), orient=BOILER)
    # Turn the upper pair of boiler studs into the chimney platform.
    chimney_bracket = engine.attach('99780', color='red', to=barrel.stud[1], by=('hole', 1), orient=BOILER @ BACK)
    front = engine.attach('18674', color='white', to=chimney_bracket.stud[0], by=('hole', 3), orient=BOILER)
    light = engine.attach('4740', color='pearl gold', to=front.open[0], by=('tube', 0), orient=BOILER)
    engine.attach('98138', color='trans clear', to=light.open[0], by=('tube', 0), orient=BOILER)
    jumper = engine.attach('15573', color='red', to=chimney_bracket.open[0], by=('hole', 0), orient=ID)
    engine.attach('3062b', color='red', to=jumper.open[0], by=('tube', 0), orient=ID)

    wagon = Assembly('sweet_wagon')
    wagon.add('3020', color='red', pose=R)
    wagon.add('3021', color='white', pose=move(0, -8, -10) @ R)
    for z in (-20, 20):
        wheels(wagon, z)
    wagon_front = wagon.add('3184', color='black', pose=move(0, -16, -30))
    wagon_rear = wagon.add('3184', color='black', pose=move(0, -16, 30) @ BACK)
    for x in (-30, 30):
        wagon.add('6191', color='dark green', pose=move(x, -48, 0) @ R)
    sweet = wagon.add('3062b', color='white', pose=move(-10, -32, -10))
    lolly = wagon.attach('3900', color='white', to=sweet.clip[0], by=('bar', 0), orient=BOILER)
    wagon.attach('98138p0d', color='white', to=lolly.open[0], by=('tube', 0), orient=BOILER)

    coach = Assembly('passenger_coach')
    coach.add('3795', color='red', pose=move(0, 0, 20) @ R)
    coach.add('3031', color='red', pose=move(0, -8, 0))
    for z in (-20, 20):
        wheels(coach, z)
    coach_front = coach.add('63082', color='black', pose=move(0, -16, -20))
    for x in (-30, 30):
        for z in (-20, 20):
            coach.add('60592c01', color='red', pose=move(x, -56, z) @ R)
    for x, angle in ((-20, -90), (20, 90)):
        coach.add('88930', color='dark green', pose=move(x, -56, 0) @ spin(UP, angle))
    coach.add('3633', color='pearl gold', pose=move(0, -24, 70) @ BACK)

    train = Assembly('Christmas_train_53')
    locomotive = train.add(engine)
    tender = train.attach(wagon, to=locomotive.connector(rear.ball[0]), by=wagon_front.ball[0], orient=spin(UP, -15))
    train.attach(coach, to=tender.connector(wagon_rear.ball[0]), by=coach_front.ball[0], orient=spin(UP, -30))
    return train


if __name__ == '__main__':
    from brickagent import check
    train = build()
    check(train)
    train.write('model.mpd')
