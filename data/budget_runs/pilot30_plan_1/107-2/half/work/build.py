"""A compact conventional mail semi with a four-axle running gear."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('compact_mail_semi')
    along = spin(UP, 90)
    reverse = spin(UP, 180)

    def put(stem, color, x, y, z, rot=ID):
        return m.add(stem, color=color, pose=move(x, y, z) @ rot)

    # Four coplanar axles. Tyres seat concentrically on their matching rims.
    for z in (-70, 90, 230, 290):
        axle = put('4600', 'light grey', 0, -8, z)
        for i in range(2):
            rim = m.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            m.add('4084', pose=rim.pose, color='black')
    put('3034', 'black', 0, -16, -30, along)
    put('3034', 'black', 0, -16, 130, along)
    put('3034', 'black', 0, -24, -30, along)
    for z in (230, 290):
        put('3062b', 'black', -10, -32, z - 10)
    put('3022', 'black', 0, -24, 70)
    put('3680c01', 'light grey', 0, -32, 90)

    # Tractor: the dedicated moulded pieces carry most of its silhouette.
    put('3032', 'red', 0, -32, 10, along)
    put('3788', 'red', 0, -40, -70, reverse)
    put('3002', 'red', 0, -56, -80, along)
    put('3010', 'red', 0, -56, -40)
    put('3010', 'red', 0, -56, 40)
    put('3821', 'red', -30, -56, -20)
    put('3822', 'red', 30, -56, -20)
    put('3021', 'blue', 0, -64, -80, along)
    put('4175', 'light grey', 0, -72, -100)
    put('3068b', 'white', 0, -72, -70)
    for x, turn in ((-10, spin(UP, -90)), (10, along)):
        mount = put('4081a', 'red', x, -32, -100, turn)
        # The horizontal hollow ring receives the lamp's underside.
        m.attach('6141', to=mount.open[1 if x < 0 else 0], by=('tube', 0), color='trans yellow')
    put('3823', 'trans clear', 0, -104, -20)
    back = put('4214', 'white', 0, -104, 40)
    roof = m.attach('4213', to=back.hinge[0], by=('hinge', 0), orient=ID, color='white')
    for x in (-30, 30):
        m.attach('3024', to=roof.stud.near((x, -104, -20)), by=('hole', 0), color='trans yellow')
        put('3957a', 'black', x, -40, 60)

    # Twelve-stud floor with a two-stud exposed coupling platform.
    put('3029', 'white', 0, -40, 190, along)
    # Bottom side course stops ahead of the two-stud-deep striped rear sill.
    for x in (-30, 30):
        put('3008', 'white', x, -64, 190, along)
        for y in (-88, -112, -136):
            put('3008', 'white', x, y, 210, along)
    put('3001p0d', 'white', 0, -64, 290, reverse)
    put('3010', 'white', 0, -88, 120)
    put('3004', 'white', -20, -112, 120)
    put('3004', 'white', 20, -112, 120)
    put('3010', 'white', 0, -136, 120)
    doors = put('3853', 'white', 0, -136, 300, reverse)
    m.attach('3856', to=doors.hinge[0], by=('hinge', 0), orient=spin(UP, -90), color='white')
    m.attach('3856', to=doors.hinge[5], by=('hinge', 0), orient=along, color='white')
    put('3032', 'white', 0, -144, 170, along)
    put('3031', 'white', 0, -144, 270)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
