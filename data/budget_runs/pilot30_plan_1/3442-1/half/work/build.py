"""A 50-piece long-nose tractor with a tall sleeper cab."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly('tractor')
    along = spin(UP, 90)

    def put(stem, color, x, y, z, orient=ID):
        return truck.add(stem, color=color, pose=move(x, y, z) @ orient)

    # Two continuous rails replace the original's layered underframe.
    for x in (-10, 10):
        put('2465', 'light grey', x, 0, 0, along)
    for z in (-120, 100, 160):
        axle = put('6157', 'black', 0, 16, z)
        for side in (0, 1):
            hub = truck.attach('6014a', to=axle.hinge[side], by=('hinge', 0), color='white')
            truck.attach('6015', to=hub.fixed[0], by=('fixed', 0), color='black')

    put('3031', 'black', 0, -8, -60)
    put('3032', 'black', 0, -8, 20)
    for x in (-50, 50):
        for y in (-32, -56):
            put('3010', 'red', x, y, 20, along)
        put('3010', 'black', x, -80, 20, along)
    put('4215b', 'black', 0, -80, 50)
    put('2456', 'black', 0, -104, 40)
    put('3001', 'black', 0, -128, 40)
    roof_mount = put('4315', 'black', 0, -136, 30)
    truck.attach('4474', to=roof_mount.hinge[0], by=('hinge', 0), orient=ID, color='black')

    # The door tops and hood establish the windshield's lower edge.
    put('3188', 'red', -30, -56, -90)
    put('3189', 'red', 30, -56, -90)
    put('3004', 'light grey', 0, -24, -110)
    put('3710', 'red', 0, -32, -110)
    hood = put('4858', 'black', 0, -56, -110)
    truck.attach('2437', to=hood.stud[0], by=('hole', 0), orient=ID, color='trans light blue')

    # The nose bracket hangs from the hood and carries both lamps and grille.
    nose = put('2436a', 'red', 0, -32, -150)
    for i in (0, 3):
        truck.attach('3024', to=nose.open[i], by=('hole', 0), color='trans yellow')
    truck.attach('2412b', to=nose.open[1], by=('hole', 0), color='chrome silver')

    for x in (-30, 30):
        outward = spin(UP, 90 if x > 0 else -90)
        mount = put('4070', 'red', x, -32, -30, outward)
        truck.attach('71137', to=mount.open[0], by=('post', 0), orient=outward @ spin(UP, 180), color='chrome silver')
    put('3010', 'red', 0, -56, -30)

    for x in (-30, 30):
        # Side-facing clips keep the forward-pointing horns clear of the roof.
        outward = spin(UP, 90 if x > 0 else -90)
        clip = put('4085c', 'light grey', x, -136, 50, outward)
        truck.attach('112', to=clip.clip[0], by=('bar', 1), orient=ID, color='chrome silver')
    put('3068b', 'black', 0, -8, 160)

    # Match the original truck's orientation in the four standard cameras.
    model = Assembly('reduced_truck')
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
