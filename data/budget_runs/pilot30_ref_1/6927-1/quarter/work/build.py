from brickagent import Assembly, ID, UP, move, spin


def build():
    """A compact six-wheel survey rover with the original twin radar dishes."""
    m = Assembly('Survey rover')
    quarter = spin(UP, 90)
    # A broad front pan ties the two longitudinal axle beams together.
    m.add('3034', color='white', pose=move(0, -8, 0))
    for side in (-1, 1):
        beam = m.add('3895', color='black', pose=move(side*70, 0, 80) @ quarter)
        for z in (0, 80, 160):
            socket = beam.socket.near((side*70, 10, z))
            pin = m.attach('3749', to=socket, by=('pin', 0),
                           orient=ID if side == 1 else spin(UP, 180), color='light grey')
            rim = m.attach('3482', to=pin.axle[0], by=('cross', 0),
                           orient=spin(UP, side*90), slide=-1.25, color='light grey')
            m.attach('3483', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
        m.add('3010', color='white', pose=move(side*40, -24, 150))
        m.add('3010p04', color='white', pose=move(side*70, -24, 60) @ spin(UP, -side*90))

    m.add('3036', color='blue', pose=move(0, -32, 120) @ quarter)
    # Three full-height window panels replace the many small cabin bricks.
    for x, z, angle in ((-50, 120, 90), (50, 120, -90), (0, 70, 0)):
        frame = m.add('4033', color='blue', pose=move(x, -104, z) @ spin(UP, angle))
        m.attach('3855b', to=frame.hinge[0], by=('hinge', 0),
                 orient=spin(UP, angle), color='trans yellow')
    roof = m.add('3036', color='trans yellow', pose=move(0, -112, 120) @ quarter)

    # Twin dishes retain the elevated side-facing arrangement of the original.
    for z in (70, 170):
        holder = m.attach('4070', to=roof.stud.near((-10, -112, z)),
                          by=('hole', 1), orient=spin(UP, -90), color='light grey')
        # The long axis of each plate is vertical, with its studs facing -X.
        upright_orient = spin((0, 0, 1), 90) @ spin((1, 0, 0), 180)
        upright = m.attach('3710', to=holder.open[0], by=('hole', 3),
                           orient=upright_orient, color='light grey')
        m.attach('3960', to=upright.hole[0], by=('stud', 0),
                        orient=upright_orient, color='light grey')

    # Two large transparent slopes form the wedge-shaped forward cockpit.
    nose = m.add('4228', color='trans dark blue', pose=move(0, -56, -10))
    m.attach('3939', to=nose.open[3], by=('hole', 4), orient=ID, color='trans dark blue')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
