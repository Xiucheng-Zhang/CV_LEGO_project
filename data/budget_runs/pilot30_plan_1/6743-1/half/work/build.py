from brickagent import Assembly, ID, UP, move, spin


def build():
    """A compact fixed-body green sports coupe, using the original inventory."""
    car = Assembly('Green sports coupe')

    def put(stem, color, x=0, y=0, z=0, turn=0):
        return car.add(stem, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Overlapping floor plates join the two narrow ends of the chassis.
    put('3035', 'light bluish grey', z=60, turn=90)
    put('3032', 'light bluish grey', z=-80, turn=90)
    put('3036', 'light bluish grey', y=-8, z=0)

    # Four working wheel mounts; the tire and rim share their molded seat.
    for x in (-30, 30):
        for z in (-100, 100):
            mount = put('2458', 'light bluish grey', x, -24, z, -90 if x < 0 else 90)
            rim = car.attach('55981', to=mount.pin[0], by=('socket', 0),
                             orient=spin(UP, 90 if x < 0 else -90),
                             slide=0, color='light bluish grey')
            car.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Front and rear bridges, and two doors resting on white sill plates.
    put('3001', 'red', y=-48, z=-100)
    for x in (-30, 30):
        put('3004', 'green', x, -48, 100, 90)
    for x in (-70, 70):
        put('3623', 'white', x, -16, 10, 90)
        put('3023b', 'green', x, -24, 0, 90)
        put('3004', 'green', x, -48, 0, 90)
    for z in (-100, 100):
        put('3034', 'green', y=-56, z=z)
    for x in (-60, 60):
        put('3034', 'green', x, -56, 0, 90)
    for z in (-60, 60):
        put('41770', 'green', -60, -64, z, 180)
        put('41769', 'green', 60, -64, z, 180)

    # Inverted slopes fill the door panels under the long side rails.
    for x in (-70, 70):
        put('3665a', 'green', x, -48, -30)
    for x in (-60, 60):
        put('3660b', 'green', x, -48, 30, 180)

    # Front fascia and lower rear deck.
    put('3023b', 'green', y=-8, z=-130)
    put('3023b', 'green', y=-16, z=-130)
    front = put('30414', 'black', y=-40, z=-130)
    put('3023b', 'green', y=-8, z=130)
    put('3023b', 'reddish brown', y=-16, z=130)
    rear = put('30414', 'black', y=-40, z=130, turn=180)
    put('3034', 'green', y=-48, z=-140)
    put('3034', 'green', y=-48, z=140)

    # Broad curved racing stripe on the nose.
    for x, color in ((-30, 'white'), (-10, 'light bluish grey'),
                     (10, 'light bluish grey'), (30, 'white')):
        put('50950', color, x, -72, -130)

    # Glazed cabin, two rear buttresses, and striped roof.
    put('58181', 'trans clear', y=-88, z=-30)
    for x in (-50, 50):
        put('4286', 'green', x, -88, 30, 180)
    roof = put('3032', 'green', y=-96, z=0)
    for x in (-30, 30):
        put('2431', 'white', x, -104, 0, 90)
    for z in (-20, 20):
        put('3068b', 'light bluish grey', y=-104, z=z)

    for x in (-30, 30):
        put('3623', 'white', x, -64, 110, 90)

    # Raised wing.
    for x in (-50, 50):
        put('3005', 'green', x, -72, 150)
    put('4162', 'green', y=-80, z=150)

    # Each fascia is a two-row studded panel carried by side studs.
    for base in (front, rear):
        top = car.attach('3460', to=base.open[0], by=('hole', 2), color='green')
        # A 2x4 plate fills the middle and extends the panel down one row.
        panel = car.attach('3020', to=top.stud[2], by=('hole', 1), color='green')
        car.attach('3069b', to=panel.stud[3], by=('hole', 0), color='yellow')
        face = spin((1, 0, 0), 90)
        if base is rear:
            face = spin(UP, 180) @ face
        bumper = car.attach('3460', to=panel.hole[0], by=('stud', 2),
                            orient=face, color='light bluish grey')
        car.attach('2412b', to=panel.stud[2], by=('hole', 0), color='black')
        if base is front:
            for index, angle in ((1, -90), (6, 90)):
                car.attach('3040b', to=bumper.stud[index], by=('hole', 1),
                           orient=face @ spin(UP, angle), color='light bluish grey')
        else:
            for index in (0, 7):
                car.attach('54200', to=bumper.stud[index], by=('hole', 0),
                           color='light bluish grey')
        for index in (0, 7):
            car.attach('54200', to=top.stud[index], by=('hole', 0),
                       color='trans clear' if base is front else 'trans orange')

    # A tiny brown cockpit and visible steering wheel.
    put('3010', 'light bluish grey', y=-32, z=-30)
    put('3004', 'reddish brown', y=-32, z=10)
    dash = put('4070', 'reddish brown', -10, -56, -30, 180)
    car.attach('30663', to=dash.open[0], by=('tube', 0), color='light bluish grey')
    return car


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
