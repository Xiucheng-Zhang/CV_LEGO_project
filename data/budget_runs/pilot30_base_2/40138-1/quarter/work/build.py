"""A compact Christmas train, retaining the locomotive, sweet wagon and coach."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    turn = spin(UP, 90)
    reverse = spin(UP, 180)

    def put(a, part, color, x=0, y=0, z=0, rotation=ID):
        return a.add(part, color=color, pose=move(x, y, z) @ rotation)

    def running_gear(a, z, mudguard='60212', wheels=True):
        f = put(a, mudguard, 'red', z=z, rotation=reverse)
        if wheels:
            axle = a.attach('4600', to=f.hole[0], by=('stud', 0), orient=reverse, color='black')
            for i in range(2):
                a.attach('93595', to=axle.bar[i], by=('clip', 0), orient=turn if i == 0 else spin(UP, -90), slide=4 if i == 0 else -4, color='black')
        return f

    engine = Assembly('locomotive')
    put(engine, '3795', 'red', rotation=turn)
    running_gear(engine, -40)
    running_gear(engine, 40)
    for x, rot in [(-30, turn), (30, spin(UP, -90))]:
        put(engine, '60592c01', 'red', x=x, y=-48, z=40, rotation=rot)
    for x, rot in [(-20, spin(UP, -90)), (20, turn)]:
        put(engine, '88930', 'dark green', x=x, y=-48, z=40, rotation=rot)
    put(engine, '3023b', 'red', y=-8, z=30)
    bracket = put(engine, '99207', 'black', y=-16, z=30)
    forward = spin((1, 0, 0), 90)
    boiler = engine.attach('6143', to=bracket.open.near((-10, -18, 16)), by=('hole', 0), orient=forward, color='red')
    boiler2 = engine.attach('6143', to=boiler.stud[0], by=('hole', 0), orient=forward, color='red')
    # The boiler's upper pair of studs carries the chimney bracket and front cap.
    chimney = engine.attach('99780', to=boiler2.stud[1], by=('hole', 1), orient=forward @ reverse, color='red')
    face = engine.attach('18674', to=chimney.stud[1], by=('hole', 1), orient=forward, color='white')
    engine.attach('4740', to=face.open[0], by=('tube', 0), orient=forward, color='pearl gold')
    top = engine.attach('15573', to=chimney.open[0], by=('hole', 0), orient=ID, color='red')
    engine.attach('3062b', to=top.open[0], by=('tube', 0), orient=ID, color='red')
    engine_tail = put(engine, '63082', 'black', y=-8, z=60, rotation=reverse)

    tender = Assembly('candy_wagon')
    put(tender, '3795', 'red', rotation=turn)
    running_gear(tender, -40, '3788')
    running_gear(tender, 40, '3788', wheels=False)
    for x, rot in [(-30, spin(UP,-90)), (30, turn)]:
        put(tender, '6191', 'dark green', x=x, y=-32, rotation=rot)
    tender_front = put(tender, '3184', 'black', y=-8, z=-50)
    tender_tail = put(tender, '63082', 'black', y=-8, z=40, rotation=reverse)
    put(tender, '15470', 'bright pink', x=-10, y=0, z=-10)

    coach = Assembly('passenger_carriage')
    put(coach, '3795', 'white', rotation=turn)
    running_gear(coach, -40)
    running_gear(coach, 40)
    for x, rot in [(-30, turn), (30, spin(UP,-90))]:
        for z in [-20, 20]:
            put(coach, '60592c01', 'red', x=x, y=-48, z=z, rotation=rot)
    for x, rot in [(-20, spin(UP,-90)), (20, turn)]:
        for z in [-20, 20]:
            put(coach, '15068', 'dark green', x=x, y=-48, z=z, rotation=rot)
    coach_front = put(coach, '3184', 'black', y=-8, z=-50)
    put(coach, '3633', 'pearl gold', y=-24, z=50, rotation=reverse)

    train = Assembly('Christmas_train_53')
    e = train.add(engine)
    t = train.attach(tender, to=e.connector(engine_tail.ball[0]), by=tender_front.ball[0], orient=spin(UP, -15))
    train.attach(coach, to=t.connector(tender_tail.ball[0]), by=coach_front.ball[0], orient=spin(UP, -30))
    return train


if __name__ == '__main__':
    from brickagent import check
    check(build())
