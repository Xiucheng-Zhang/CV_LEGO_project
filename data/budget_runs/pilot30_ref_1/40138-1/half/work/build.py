"""A compact, three-car Christmas train, using the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def put(model, part, color, x=0, y=0, z=0, rotation=ID):
    return model.add(part, color=color, pose=move(x, y, z) @ rotation)


def chassis(model, length, axles, guard):
    put(model, '3795' if length == 6 else '3034', 'white', rotation=spin(UP, 90))
    for z in axles:
        put(model, guard, 'red', z=z, rotation=spin(UP, 180))
        axle = put(model, '4600', 'black', y=16, z=z)
        for i in range(2):
            model.attach('93595', to=axle.bar[i], by=('clip', 0),
                         orient=spin(UP, -90 if i == 0 else 90),
                         slide=1 if i == 0 else -1, color='black')


def engine():
    m = Assembly('locomotive')
    chassis(m, 6, [-40, 20, 60], '60212')
    # The long side plates replace the many small layers of the original.
    for x in [-30, 30]:
        put(m, '3666', 'red', x=x, y=-8, z=0, rotation=spin(UP, 90))
        put(m, '60592c01', 'red', x=x, y=-56, z=40, rotation=spin(UP, 90))
    put(m, '3023b', 'red', x=-30, y=-64, z=40, rotation=spin(UP, 90))
    put(m, '3023b', 'red', x=30, y=-64, z=40, rotation=spin(UP, 90))
    put(m, '3031', 'red', y=-72, z=40)
    for x, angle in [(-20, -90), (20, 90)]:
        put(m, '88930', 'dark green', x=x, y=-72, z=40, rotation=spin(UP, angle))
    put(m, '3004', 'dark green', y=-24, z=30)
    bracket = put(m, '99207', 'black', y=-32, z=30)
    # Horizontal round bricks form the boiler; the forward bracket carries the chimney.
    boiler_rotation = spin((1, 0, 0), 90)
    b1 = m.attach('6143', to=bracket.open[0], by=('hole', 1), orient=boiler_rotation, color='red')
    b2 = m.attach('6143', to=b1.stud[0], by=('hole', 0), orient=boiler_rotation, color='red')
    # The original chimney mounting and front rings use exact LDraw stud positions.
    put(m, '99780', 'red', y=-54, z=-40, rotation=spin((0, 0, 1), 180) @ spin((1, 0, 0), 90))
    put(m, '3023b', 'red', y=-34, z=-40, rotation=spin((0, 0, 1), 180) @ spin((1, 0, 0), 90))
    front_rotation = spin((1, 0, 0), 90)
    ring = put(m, '4032a', 'dark green', y=-44, z=-48, rotation=front_rotation)
    ring2 = m.attach('18674', to=ring.stud[0], by=('hole', 0), orient=front_rotation, color='white')
    dish = m.attach('4740', to=ring2.open[0], by=('tube', 0), orient=front_rotation, color='pearl gold')
    m.attach('98138', to=dish.open[0], by=('tube', 0), color='trans clear', orient=front_rotation)
    for x in [-30, 30]:
        put(m, '48336', 'pearl gold', x=x, y=-16, z=-20,
            rotation=spin(UP, -90 if x < 0 else 90))
    nose = put(m, '93274', 'red', y=-8, z=-50)
    for x in [-10, 10]:
        put(m, '61409b', 'black', x=x, y=12, z=-64,
            rotation=spin((0, 0, 1), 180) @ spin((1, 0, 0), 90))
    for x in [-30, 30]:
        m.attach('98138', to=nose.open.near((x,2,-64)), by=('tube', 0),
                 orient=front_rotation, color='trans clear')
    put(m, '15573', 'red', y=-76, z=-42)
    put(m, '3062b', 'red', y=-100, z=-42)
    put(m, '3023b', 'dark green', y=-8, z=50)
    rear = put(m, '63082', 'black', y=-16, z=60, rotation=spin(UP, 180))
    return m, rear.ball[0]


def candy_wagon():
    m = Assembly('candy wagon')
    chassis(m, 6, [-40, 40], '3788')
    for x in [-30, 30]:
        put(m, '3666', 'red', x=x, y=-8, rotation=spin(UP, 90))
        put(m, '6191', 'dark green', x=x, y=-40, rotation=spin(UP, 90 if x < 0 else -90))
    put(m, '3023b', 'red', y=-8, z=-50)
    front = put(m, '3184', 'black', y=-16, z=-50)
    put(m, '3023b', 'dark green', y=-8, z=30)
    rear = put(m, '63082', 'black', y=-16, z=40, rotation=spin(UP, 180))
    for z in [-50, 50]:
        put(m, '4865b', 'red', y=-40, z=z, rotation=spin(UP, 180 if z<0 else 0))
    # A tall candy cane and two swirled sweets make the load recognizable.
    for i, c in enumerate(['white', 'red', 'white', 'red']):
        put(m, '6141', c, x=-10, y=-8*(i+1), z=10)
    put(m, '6091', 'red', x=-10, y=-48, z=10)
    put(m, '3070b', 'red', x=-10, y=-48, z=10)
    for x, z, c in [(10,-10,'bright pink'), (-10,-30,'reddish brown')]:
        put(m, '3062b', 'white', x=x, y=-24, z=z)
        put(m, '15470', c, x=x, y=-24, z=z)
    return m, front.ball[0], rear.ball[0]


def coach():
    m = Assembly('passenger coach')
    chassis(m, 8, [-40, 40], '60212')
    for x in [-30, 30]:
        put(m, '3460', 'red', x=x, y=-8, rotation=spin(UP, 90))
        for z in [-20, 20]:
            put(m, '60592c01', 'red', x=x, y=-56, z=z, rotation=spin(UP, 90))
    for x in [-20,20]:
        put(m, '3795', 'red', x=x, y=-64, rotation=spin(UP, 90))
    for x,angle in [(-20,-90),(20,90)]:
        for z in [-40,40]:
            put(m, '15068', 'dark green', x=x,y=-64,z=z,rotation=spin(UP,angle))
    put(m,'3020','red',y=-72)
    put(m,'3003','red',y=-96)
    for x in [-30,30]:
        for y in [-80,-88]:
            put(m,'3023b','trans clear',x=x,y=y,rotation=spin(UP,90))
    for x,angle in [(-20,-90),(20,90)]:
        put(m,'15068','dark green',x=x,y=-88,rotation=spin(UP,angle))
    for z in [-70,70]:
        put(m,'3633','pearl gold',y=-40 if z < 0 else -32,z=z)
    put(m,'3023b','dark green',y=-8,z=-70)
    front = put(m,'3184','black',y=-16,z=-70)
    return m, front.ball[0]


def build():
    model = Assembly('Christmas train — reduced pieces')
    locomotive, rear = engine()
    first = model.add(locomotive)
    wagon, front, rear2 = candy_wagon()
    middle = model.attach(wagon, to=first.connector(rear), by=front, orient=spin(UP, -15))
    passenger, front2 = coach()
    model.attach(passenger, to=middle.connector(rear2), by=front2, orient=spin(UP,-30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
