"""A 42-piece version of the green Street Speeder."""
from brickagent import Assembly, UP, move, spin


def build():
    car = Assembly('Street Speeder — reduced')

    def put(part, color, x, y, z, yaw=0):
        return car.add(part, color=color,
                       pose=move(x, y, z) @ spin(UP, yaw))

    # Two floor sections locked by a spine and a wide cockpit floor.
    put('3035', 'light bluish grey', 0, 0, 0, 90)
    put('3032', 'light bluish grey', 0, 0, -140, 90)
    put('2445', 'dark bluish grey', 0, -8, -80, 90)

    put('3036', 'light bluish grey', 0, -16, -60)

    # Original wheel assemblies; green bricks form the door panels.
    for z in (-160, 40):
        for side in (-1, 1):
            put('2458', 'light bluish grey', side * 30, -24, z,
                        side * 90)
            wheel = put('55981', 'light bluish grey', side * 60, -14, z,
                        -side * 90)
            car.attach('30648', to=wheel.fixed[0], by=('fixed', 0),
                       orient=spin(UP, -side * 90), color='rubber black')

    for x in (-70, 70):
        for z in (-80, -40):
            put('3004', 'green', x, -40, z, 90)

    # Broad end panels and two long side sills form the green silhouette.
    for z in (-140, 20):
        put('3034', 'green', 0, -56, z)
    for x in (-60, 60):
        put('3034', 'green', x, -48, -60, 90)
    put('3460', 'green', 0, -64, -150)
    put('3034', 'green', 0, -64, 40)

    # Curved racing stripes also cover the stepped front deck.
    for x, color in ((-30, 'white'), (-10, 'light bluish grey'),
                     (10, 'light bluish grey'), (30, 'white')):
        put('50950', color, x, -80, -170)
    bumper = put('30414', 'black', 0, -32, -190)
    fascia = car.attach('3034', to=bumper.open[1], by=('hole', 6),
                        orient=spin((1, 0, 0), 90), color='green')
    car.attach('3069b', to=fascia.stud[7], by=('hole', 0),
               orient=spin((1, 0, 0), 90), color='yellow')

    # Glazed cabin, rear pillars, and striped roof.
    put('58181', 'trans clear', 0, -80, -90)
    for x in (-50, 50):
        put('4286', 'green', x, -80, -30, 180)
    put('3032', 'green', 0, -88, -60)
    for x in (-30, 30):
        put('2431', 'white', x, -96, -60, 90)

    # Raised rear spoiler.
    for x in (-50, 50):
        put('3005', 'green', x, -88, 50)
    put('4162', 'green', 0, -96, 50)
    return car


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
