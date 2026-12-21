"""A compact red heavy tractor and two-axle low trailer, 51 pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('red_truck_and_trailer')
    turn = spin(UP, 90)

    def put(part, color, x=0, y=0, z=0, orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    # The small wheels sit one plate lower than the large tractor tyres.
    for z, y, tyre in [(-40, 8, '30648'), (100, 0, '30391'),
                       (420, 8, '30648'),
                       (500, 8, '30648')]:
        axle = put('6249', 'dark bluish grey', y=y, z=z)
        for side, pin in [(-1, 0), (1, 1)]:
            rim = model.attach('51377', color='metallic silver',
                               to=axle.pin[pin], by=('socket', 0),
                               orient=spin(UP, side * 90))
            model.attach(tyre, color='rubber black',
                         to=rim.fixed[0], by=('fixed', 0),
                         orient=spin(UP, side * 90))

    put('3020', 'red', y=0, z=-40)
    put('3035', 'black', y=-8, z=20, orient=turn)
    put('2445', 'black', y=-8, z=220, orient=turn)
    # The forward trailer axle bridges the seam between the deck plates.
    for z in [360, 480]:
        put('3032', 'dark bluish grey', y=0, z=z, orient=turn)

    put('3010', 'red', y=-32, z=-30)
    put('3010', 'red', y=-56, z=-30)
    put('3032', 'red', y=-64, z=-20)
    for x in [-50, 50]:
        put('3010', 'red', x=x, y=-88, z=0, orient=turn)
        headlight = put('4070', 'red', x=x, y=-88, z=-50)
        model.attach('6141', color='trans clear',
                     to=headlight.open[0], by=('tube', 0))
    put('3010', 'red', y=-88, z=-50)
    front = put('2436a', 'red', y=-56, z=-50)
    model.attach('2412b', color='metallic silver',
                 to=front.open[1], by=('hole', 0))

    put('4176', 'trans brown', y=-136, z=-30)
    for x in [-50, 50]:
        put('4864a', 'trans brown', x=x, y=-136, z=0,
            orient=spin(UP, 90 if x < 0 else -90))
    put('3032', 'red', y=-144)
    put('43710', 'red', x=30, y=-168, z=30)
    put('43711', 'red', x=-30, y=-168, z=30)
    put('3039', 'red', y=-168, z=-10)
    put('3003', 'red', y=-168, z=20)
    rear = put('2436a', 'red', y=-136, z=30, orient=spin(UP, 180))
    model.attach('3032', color='red', to=rear.open[2], by=('hole', 8),
                 orient=spin((1, 0, 0), -90))

    for side in [-1, 1]:
        put('3021', 'tan', x=side*20, y=-16, z=310, orient=turn)
        put('3010', 'red', x=side*30, y=-40, z=300, orient=turn)
    return model


if __name__ == '__main__':
    from brickagent import check
    truck = build()
    check(truck)
    truck.write('model.mpd')
