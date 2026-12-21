"""A 41-piece, six-wheel version of the mobile space laboratory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Mobile space laboratory')
    along = spin(UP, 90)
    # Two long Technic rails carry all six wheels.
    rails = []
    for x in (-70, 70):
        rail = model.add('3895', color='black', pose=move(x, -24, 80) @ along)
        rails.append(rail)
        for z in (0, 80, 160):
            pin = model.attach('3749', to=rail.socket.near((x, -14, z)),
                               by=('pin', 0), orient=ID if x > 0 else spin(UP, 180),
                               color='light grey')
            rim = model.attach('3482', to=pin.axle[0], by=('cross', 0),
                               orient=spin(UP, 90 if x < 0 else -90), slide=-1.25, color='light grey')
            model.attach('3483', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    foredeck = model.attach('3035', to=rails[0].open.near((-70, -24, -30)),
                           by=('hole', 0), orient=ID, color='black')
    # White lower walls raise the cabin above the running gear.
    supports = []
    for rail, x in zip(rails, (-70, 70)):
        lower = model.attach('3010', to=rail.open.near((x, -24, 110)),
                             by=('hole', 0 if x < 0 else 3), orient=ID, color='white')
        support = model.attach('3010p04', to=lower.stud[1 if x < 0 else 2],
                               by=('hole', 0), orient=along, color='white')
        supports.append(support)
    floor = model.attach('3036', to=supports[0].stud[0], by=('hole', 17),
                         orient=along, color='blue')
    # Three tall windows replace the original many-layer cabin walls.
    windows = []
    # Side windows sit at x=+/-50, with their centers at z=140.
    for x, orientation in ((-50, along), (50, spin(UP, -90))):
        window = model.attach('4033', to=floor.stud.near((x, -80, 110 if x < 0 else 170)),
                              by=('hole', 0), orient=orientation, color='blue')
        model.attach('3855b', to=window.hinge[0], by=('hinge', 0),
                     orient=orientation, color='trans yellow')
        windows.append(window)
    front = model.attach('4033', to=floor.stud.near((-30, -80, 90)),
                         by=('hole', 0), orient=ID, color='blue')
    model.attach('3855b', to=front.hinge[0], by=('hinge', 0), orient=ID,
                 color='trans yellow')
    roof = model.attach('3036', to=windows[0].open[0], by=('hole', 17),
                        orient=along, color='trans yellow')
    # The twin dishes keep the original sideways-facing arrangement.
    for z in (90, 190):
        foot = model.attach('4070', to=roof.stud.near((-10, -160, z)),
                            by=('hole', 1), orient=spin(UP, -90), color='light grey')
        mast = model.attach('3710', to=foot.open[0], by=('hole', 0),
                            orient=spin((0, 0, 1), -90), color='light grey')
        dish = model.attach('3960', to=mast.hole[3], by=('stud', 0),
                            orient=spin((0, 0, 1), -90), color='light grey')
    cockpit = model.attach('4228', to=foredeck.stud.near((-50, -32, -30)),
                           by=('hole', 0), orient=ID, color='trans dark blue')
    model.attach('3939', to=cockpit.open[4], by=('hole', 4), orient=ID,
                 color='trans dark blue')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
