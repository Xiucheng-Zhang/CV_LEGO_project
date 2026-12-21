from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_space_rover')
    chassis = model.add('3009', color='white', pose=spin(UP, 90))
    # Horizontal aerial bars carry two wheels each. Headlight bricks hold
    # those bars below the chassis, leaving clearance for the blue nose.
    for z in [-50, 50]:
        holder = model.attach('4070', to=chassis.hole.near((0, 24, z)),
            by=('stud', 0), orient=spin(UP, 90), color='light grey')
        axle = model.attach('3957a', to=holder.clip[0], by=('bar', 0),
            orient=spin((0, 0, 1), 90), slide=-16, color='black')
        for slide in [-22, 42]:
            rim = model.attach('3482', to=axle.bar[0], by=('cross', 0),
                orient=spin(UP, 90), slide=slide, color='light grey')
            model.attach('3483', to=rim.fixed[0], by=('fixed', 0),
                orient=spin(UP, 90), color='rubber black')
    for z in [-30, 30]:
        wall = model.attach('4033', to=chassis.stud.near((0, 0, z)),
            by=('hole', 1), orient=ID, color='blue')
    roof = model.attach('3036', to=wall.open[1], by=('hole', 33),
                        orient=spin(UP, 90), color='trans yellow')
    model.attach('4228', to=chassis.stud.near((0, 0, -50)), by=('hole', 2),
                 orient=ID, color='trans dark blue')
    for x in [-40, 60]:
        mount = model.attach('4070', to=roof.stud.near((x, -80, -70)), by=('hole', 1),
            orient=spin(UP, 180), color='light grey')
        model.attach('3960', to=mount.hole[0], by=('stud', 0), color='light grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
