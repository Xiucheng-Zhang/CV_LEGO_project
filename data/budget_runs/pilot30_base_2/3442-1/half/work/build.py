"""Fifty-piece version of the red, three-axle highway tractor."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly('tractor')
    def add(part, color, x, y, z, rotation=ID):
        return truck.add(part, color=color, pose=move(x, y, z) @ rotation)

    # The original two long rails carry all three axles and both cab floors.
    for x in (-10, 10):
        add('2465', 'light grey', x, -48, 120, spin(UP, 90))
    for z in (0, 220, 280):
        axle = add('6157', 'black', 0, -32, z)
        for i in (0, 1):
            rim = truck.attach('6014a', to=axle.hinge[i], by=('hinge', 0), color='white')
            truck.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')
    add('3031', 'black', 0, -56, 60)
    add('3032', 'black', 0, -56, 140)
    add('3788', 'red', 0, -64, 0)

    # One brick carries the front bracket, grille, headlights and wedge hood.
    support = add('3004', 'light grey', 0, -72, -30)
    front = truck.attach('2436a', to=support.stud[0], by=('hole', 0), orient=ID, color='red')
    for i in (0, 3):
        truck.attach('3024', to=front.open[i], by=('hole', 0), color='trans yellow')
    truck.attach('2412b', to=front.open[1], by=('hole', 0), color='chrome silver')
    hood = add('4858', 'black', 0, -104, 10)
    truck.attach('2437', to=hood.stud[0], by=('hole', 0), orient=ID, color='trans light blue')
    add('3188', 'red', -30, -104, 30)
    add('3189', 'red', 30, -104, 30)

    # Keep the broad red sleeper sides and the full-height sloping black roof.
    for x in (-50, 50):
        for y, color in ((-80, 'red'), (-104, 'red'), (-128, 'black')):
            add('3010', color, x, y, 140, spin(UP, 90))
    add('4215b', 'black', 0, -128, 170)
    add('2456', 'black', 0, -152, 160)
    add('3001', 'black', 0, -176, 160)
    hinge = add('4315', 'black', 0, -184, 150)
    truck.attach('4474', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='black')

    # Chrome stacks and roof horns are retained as the truck's signature details.
    for x, angle in ((-30, -90), (30, 90)):
        mount = add('4070', 'red', x, -80, 90, spin(UP, angle))
        truck.attach('71137', to=mount.open[0], by=('post', 0),
                     orient=spin(UP, -angle), color='chrome silver')
    for x, angle in ((-30, -90), (30, 90)):
        clip = add('4085c', 'light grey', x, -184, 170, spin(UP, angle))
        truck.attach('112', to=clip.clip[0], by=('bar', 1), orient=ID, color='chrome silver')
    for x in (-50, 50):
        add('3040b', 'black', x, -152, 130)

    model = Assembly('reduced_truck')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
