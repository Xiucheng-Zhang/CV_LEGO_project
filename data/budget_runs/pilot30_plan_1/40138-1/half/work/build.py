"""A reduced, three-car Christmas sweet train made from the original stock."""
from brickagent import Assembly, ID, UP, move, spin

Q = spin(UP, 90)
HALF = spin(UP, 180)
FORWARD = spin((1, 0, 0), 90)


def put(a, part, color, x=0, y=0, z=0, orient=ID):
    return a.add(part, color=color, pose=move(x, y, z) @ orient)


def wheels(a, positions, arch='60212'):
    for z in positions:
        holder = put(a, '4600', 'black', y=16, z=z)
        a.attach(arch, to=holder.stud[0], by=('hole', 0), orient=ID, color='red')
        for side in range(2):
            a.attach('93595', to=holder.bar[side], by=('clip', 0),
                     orient=spin(UP, -90 if side == 0 else 90),
                     slide=2 if side == 0 else -2, color='black')


def engine():
    a = Assembly('locomotive')
    wheels(a, [-40, 0, 40])
    put(a, '3795', 'red', orient=Q)
    deck = put(a, '3031', 'red', y=-8, z=-20)
    for x in (-30, 30):
        put(a, '3023b', 'red', x=x, y=-8, z=40, orient=Q)
    coupling = put(a, '63082', 'black', y=-8, z=40, orient=HALF)
    # Cab side glazing and a single, broad curved roof.
    for x in (-30, 30):
        put(a, '60592c01', 'red', x=x, y=-56, z=40, orient=Q)
    put(a, '3031', 'red', y=-64, z=40)
    put(a, '88930', 'dark green', x=20, y=-64, z=40, orient=Q)
    put(a, '88930', 'dark green', x=-20, y=-64, z=40, orient=spin(UP, -90))
    # Boiler is seated on a real side-facing bracket.
    put(a, '3023b', 'red', y=-16, z=10)
    put(a, '3023b', 'red', y=-24, z=10)
    bracket = put(a, '99207', 'black', y=-32, z=10)
    boiler = a.attach('6143', to=bracket.open[0], by=('hole', 1), orient=FORWARD, color='red')
    boiler = a.attach('6143', to=boiler.stud[0], by=('hole', 0), orient=FORWARD, color='red')
    # An inverted bracket turns the boiler's forward studs upwards for the stack.
    chimney_bracket = a.attach('99780', to=boiler.stud[3], by=('hole', 0),
                               orient=FORWARD @ HALF, color='red')
    stack_base = a.attach('15573', to=chimney_bracket.open[0], by=('hole', 2), orient=ID, color='red')
    a.attach('3062b', to=stack_base.open[0], by=('tube', 0), orient=ID, color='red')
    face = a.attach('4032a', to=chimney_bracket.stud[0], by=('hole', 3), orient=FORWARD, color='dark green')
    face = a.attach('18674', to=face.stud[0], by=('hole', 0), orient=FORWARD, color='white')
    dish = a.attach('4740', to=face.open[0], by=('tube', 0), orient=FORWARD, color='pearl gold')
    a.attach('98138', to=dish.open[0], by=('tube', 0), orient=FORWARD, color='trans clear')
    front = put(a, '93274', 'red', y=-16, z=-50)
    for x in (-10, 10):
        a.attach('61409b', to=front.open.near((x, 14, -64)), by=('hole', 2), orient=FORWARD @ HALF, color='black')
    # Two long gold side rails, each held by a centered clip.
    for x in (-30, 30):
        clip = put(a, '15712', 'red', x=x, y=-16, z=-30)
        a.attach('30374', to=clip.clip[0], by=('bar', 0), orient=FORWARD, slide=0, color='pearl gold')
    return a, coupling.ball[0]


def sweet_wagon():
    a = Assembly('sweet wagon')
    wheels(a, [-40, 40], '3788')
    floor = put(a, '3795', 'white', orient=Q)
    front = put(a, '3184', 'black', y=-8, z=-50)
    rear = put(a, '63082', 'black', y=-8, z=40, orient=HALF)
    for x in (-30, 30):
        put(a, '3710', 'red', x=x, y=-8, orient=Q)
        put(a, '6191', 'dark green', x=x, y=-40, orient=Q)
    # A narrow pedestal lifts the candy above the green wagon walls.
    parcel = put(a, '3004', 'dark green', y=-24, z=-10)
    stripe = a.attach('3023b', to=parcel.stud[0], by=('hole', 0), orient=ID, color='white')
    cane = stripe.stud[0]
    for shade in ('white', 'red', 'white'):
        segment = a.attach('6141', to=cane, by=('tube', 0), orient=ID, color=shade)
        cane = segment.stud[0]
    a.attach('6091', to=cane, by=('hole', 0), orient=ID, color='red')
    # A hollow stud grips the lollipop's shaft.
    socket = put(a, '3062b', 'white', x=10, y=-24, z=10)
    lolly = a.attach('3900', to=socket.open[0], by=('post', 0),
                     orient=FORWARD, color='white')
    a.attach('98138p0d', to=lolly.open[0], by=('tube', 0), color='white')
    cone_socket = put(a, '3062b', 'white', x=10, y=-24, z=-30)
    cone = a.attach('11610', to=cone_socket.open[0], by=('post', 0), orient=ID, color='tan')
    a.attach('15470', to=cone.open[0], by=('tube', 0), orient=ID, color='reddish brown')
    sweet_base = a.attach('6141', to=stripe.stud[1], by=('tube', 0), orient=ID, color='white')
    a.attach('15470', to=sweet_base.stud[0], by=('tube', 0), orient=ID, color='bright pink')
    return a, front.ball[0], rear.ball[0]


def carriage():
    a = Assembly('passenger carriage')
    wheels(a, [-40, 40])
    put(a, '3795', 'white', orient=Q)
    front = put(a, '3184', 'black', y=-8, z=-50)
    for x in (-30, 30):
        put(a, '3710', 'red', x=x, y=-8, orient=Q)
        for z in (-20, 20):
            put(a, '60592c01', 'red', x=x, y=-56, z=z, orient=Q)
        put(a, '3666', 'red', x=x, y=-64, orient=Q)
    put(a, '3023b', 'red', y=-8, z=50)
    for z in (-50, 50):
        put(a, '3633', 'pearl gold', y=-32, z=z)
        for x in (-30, 30):
            put(a, '3062b', 'white', x=x, y=-56, z=z)
    put(a, '3795', 'red', y=-72, orient=Q)
    put(a, '3003', 'red', y=-96)
    # Three transverse roof bays; the central bay is raised on clear glass.
    for x, orient in ((20, Q), (-20, spin(UP, -90))):
        for z in (-40, 40):
            put(a, '15068', 'dark green', x=x, y=-64, z=z, orient=orient)
        put(a, '3065', 'trans clear', x=30 if x>0 else -30, y=-88, orient=Q)
        put(a, '15068', 'dark green', x=x, y=-88, orient=orient)
    return a, front.ball[0]


def build():
    model = Assembly('Christmas sweet train — reduced')
    locomotive, rear = engine()
    engine_occ = model.add(locomotive)
    wagon, front, rear2 = sweet_wagon()
    wagon_occ = model.attach(wagon, to=engine_occ.connector(rear), by=front, orient=spin(UP, -15))
    coach, front2 = carriage()
    model.attach(coach, to=wagon_occ.connector(rear2), by=front2, orient=spin(UP, -30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
