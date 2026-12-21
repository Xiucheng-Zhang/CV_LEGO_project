from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly('Street Speeder — reduced')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Three interlocking floor plates retain the long, low chassis.
    put('3035', 'light bluish grey', 0, 0, 0, 90)
    put('3032', 'light bluish grey', 0, 0, -140, 90)
    put('3036', 'light bluish grey', 0, -8, -60)

    # Four independent wheel pins, with the original rims and tyres.
    for z in (-180, 60):
        for side in (-1, 1):
            mount = put('2458', 'light bluish grey', side * 30, -24, z, side * 90)
            rim = model.attach('55981', color='light bluish grey',
                               to=mount.pin[0], by=('socket', 0))
            model.attach('30648', color='rubber black',
                         to=rim.fixed[0], by=('fixed', 0))
        bumper = put('30414', 'black', 0, -48, z + (-10 if z < 0 else 10),
                     0 if z < 0 else 180)
        model.attach('3069b', color='yellow', to=bumper.open[1],
                     by=('hole', 0))
        put('3034', 'green', 0, -56, z)

    # Broad bonnet and rear shoulder panels.
    put('3034', 'green', 0, -64, -140)
    put('3034', 'green', 0, -64, -40)
    for x in (-20, 20):
        put('3020', 'green', x, -64, 20, 90)

    # Curved white racing stripe on the bonnet.
    for x in (-10, 10):
        put('50950', 'white', x, -80, -170)
    for x in (-70, 70):
        put('54200', 'trans clear', x, -56, -190)

    # Glazed front and sloping rear pillars support the striped roof.
    put('58181', 'trans clear', 0, -88, -90)
    for x in (-50, 50):
        put('4286', 'green', x, -88, -30, 180)
    put('3032', 'green', 0, -96, -60)
    for x in (-30, 30):
        put('2431', 'white', x, -104, -60, 90)

    # The rear wing sits above the tail on two short pylons.
    for x in (-50, 50):
        put('3024', 'green', x, -64, 70)
    put('4162', 'green', 0, -72, 70)
    # Sideways plates close the doors with just two pieces per side.
    for side in (-1, 1):
        put('4070', 'reddish brown', side * 50, -32, -50, side * 90)
        rotation = (0, -side, 0, 0, 0, -side, 1, 0, 0)
        model.add('3034', color='green',
                  pose=Pose(rotation, (side * 66, -32, -60)))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
