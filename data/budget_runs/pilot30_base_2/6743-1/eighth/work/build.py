from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact green street speeder')
    base = model.add('3036', color='light bluish grey', pose=spin(UP, 90))
    mounts = {}
    for x in (-50, 50):
        for z in (-60, 60):
            orientation = spin(UP, 90 if x > 0 else -90)
            target = base.stud.near((x, 0, z))
            source_index = 0 if (target.at[2] - z) * (1 if x > 0 else -1) < 0 else 1
            bearing = model.attach('2458', to=target, by=('hole', source_index), orient=orientation, color='light bluish grey')
            mounts[x, z] = bearing
            wheel_orientation = orientation @ spin(UP, 180)
            rim = model.attach('55981', to=bearing.pin[0], by=('socket', 0), orient=wheel_orientation, color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), orient=wheel_orientation, color='rubber black')

    rails = {}
    for x in (-50, 50):
        # Long green side panels connect both wheel bearings on each side.
        rail = model.attach('3034', to=mounts[x, -60].stud.near((x, -24, -70)), by=('hole', 1 if x < 0 else 0), orient=spin(UP, 90), color='green')
        rails[x] = rail
        model.attach('50950', to=rail.stud.near((-30 if x < 0 else 30, -32, -70)), by=('hole', 3), orient=ID, color='white')

    screen = model.attach('58181', to=rails[-50].stud.near((-50, -32, -30)), by=('hole', 0), orient=ID, color='trans clear')
    roof = model.attach('3032', to=screen.stud[0], by=('hole', 0), orient=ID, color='green')
    for x in (-30, 30):
        model.attach('2431', to=roof.stud.near((x, -64, 10)), by=('hole', 0), orient=spin(UP, 90), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
