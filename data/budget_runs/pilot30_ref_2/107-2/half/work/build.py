"""A compact three-axle mail tractor and enclosed white semi-trailer."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Mail truck')
    quarter = spin(UP, 90)

    def add(part, color, x, y, z, orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    # A continuous ladder chassis ties the tractor and trailer together.
    add('3034', 'black', 0, -16, -30, quarter)
    add('3034', 'black', 0, -24, -30, quarter)
    add('3034', 'black', 0, -24, 130, quarter)
    add('3022', 'black', 0, -16, 110)
    add('3022', 'black', 0, -32, 150)
    add('3001p0d', 'white', 0, -32, 330, quarter)

    for z in (-70, 110, 330):
        axle = add('4600', 'light grey', 0, -8, z)
        for i in range(2):
            rim = model.attach('4624', color='light grey', to=axle.hinge[i], by=('hinge', 0))
            model.add('4084', color='black', pose=rim.pose)

    # The original cab silhouette, with its doors, screen and hinged roof.
    add('3032', 'red', 0, -32, 10, quarter)
    add('3788', 'red', 0, -40, -70, spin(UP, 180))
    add('3002', 'red', 0, -56, -80, quarter)
    add('3010', 'red', 0, -56, -40)
    add('3010', 'red', 0, -56, 40)
    add('3821', 'red', -30, -56, -20)
    add('3822', 'red', 30, -56, -20)
    for x in (-30, 30):
        add('3023b', 'blue', x, -64, -30, quarter)
        add('4085a', 'blue', x, -64, 40, spin(UP, 180))
    add('3823', 'trans clear', 0, -112, -20)
    support = add('4214', 'white', 0, -112, 40)
    model.attach('4213', color='white', to=support.hinge[0], by=('hinge', 0), orient=ID)
    for x in (-30, 30):
        add('3024', 'trans yellow', x, -128, -20)
    add('4175', 'light grey', 0, -64, -100)
    add('3068b', 'white', 0, -72, -90)
    add('3023b', 'blue', 0, -64, -80)

    # Four brick courses retain the tall, flat sides; staggered seams bind them.
    add('3029', 'white', 0, -40, 250, quarter)
    for layer in range(4):
        y = -64 - 24 * layer
        for x in (-30, 30):
            if layer % 2 == 0:
                add('3008', 'white', x, y, 230, quarter)
                add('3009', 'white', x, y, 370, quarter)
            else:
                add('3009', 'white', x, y, 210, quarter)
                add('3008', 'white', x, y, 350, quarter)


    # Recessed lower cross-members fit between the long side walls.
    for y in (-64, -88):
        add('3004', 'white', 0, y, 160)
    add('3622', 'white', -10, -112, 140)
    add('3010', 'white', 0, -136, 140)

    rear = add('3853', 'white', 0, -112, 440, spin(UP, 180))
    # Close both shutter leaves on the rear frame's outside hinges.
    model.attach('3856', color='white', to=rear.hinge[0], by=('hinge', 0), orient=spin(UP, -90))
    model.attach('3856', color='white', to=rear.hinge[5], by=('hinge', 0), orient=quarter)
    add('3010', 'white', 0, -136, 440)
    add('3029', 'white', 0, -144, 250, quarter)
    add('3031', 'white', 0, -144, 410)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
