"""A compact Street Speeder retaining the original racing-car silhouette."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Street Speeder — reduced')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The overlapping upper plates are the chassis; the wheel carriers hang
    # from it, avoiding a second layer of floor plates.
    for z in (-80, 80):
        for x in (-30, 30):
            rotation = spin(UP, 90 if x > 0 else -90)
            axle = model.add('2458', color='light bluish grey',
                             pose=move(x, -24, z) @ rotation)
            rim = model.attach('55981', to=axle.pin[0], by=('socket', 0),
                               orient=rotation @ spin(UP, 180),
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                         orient=rotation @ spin(UP, 180), color='rubber black')
            if z == 80:
                model.attach('3004', to=axle.stud[0], by=('hole', 0),
                             orient=rotation, color='green')
    put('3001', 'red', 0, -48, -80)

    # Transverse decks and overlapping longitudinal side panels.
    for z in (-100, -60, 60, 100):
        put('3034', 'green', 0, -56, z)
    for x in (-60, 60):
        put('3034', 'green', x, -64, 0, 90)

    # Green doors hang from the side rails.
    for x in (-70, 70):
        put('3004', 'green', x, -56, 0, 90)

    # Paired white curved slopes preserve the bonnet's racing stripe.
    for x, color in ((-10, 'white'), (10, 'white')):
        put('50950', color, x, -80, -90)
    for x in (-70, 70):
        put('3023b', 'trans clear', x, -64, -100, 90)

    put('58181', 'trans clear', 0, -88, 10)
    for x in (-50, 50):
        put('4286', 'green', x, -88, 50, 180)
    put('3032', 'green', 0, -96, 20)
    for x in (-30, 30):
        put('2431', 'white', x, -104, 20, 90)

    # Upright green bumper panels close the front and rear chassis.
    for z, turn in ((-110, 0), (110, 180)):
        bumper = put('30414', 'black', 0, -48, z, turn)
        panel = model.attach('3020', to=bumper.open[0], by=('hole', 1),
                             color='green')
        model.attach('3069b', to=panel.stud[3], by=('hole', 0),
                     color='yellow')

    # Raised rear wing.
    for x in (-50, 50):
        put('3005', 'green', x, -80, 110)
    put('4162', 'green', 0, -88, 110)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
