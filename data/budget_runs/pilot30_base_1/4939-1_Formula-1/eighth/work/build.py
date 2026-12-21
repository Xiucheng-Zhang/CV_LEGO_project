from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_formula_one')
    # A narrow yellow spine keeps the wheels exposed, as on the original racer.
    chassis = model.add('3034', pose=spin(UP, 90), color='yellow')
    for x in (-10, 10):
        for z in (-60, 60):
            rotation = spin(UP, 90 if x > 0 else -90)
            # The wheel bricks sit below the spine, with their pins facing out.
            mount = model.attach('2458', to=chassis.hole.near((x, 8, z-10)),
                                 by=('stud', 0 if x > 0 else 1), orient=rotation,
                                 color='light bluish grey')
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0),
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    nose = model.attach('3298', to=chassis.stud.near((-10, 0, -70)),
                        by=('hole', 2), orient=ID, color='yellow')
    model.attach('3666', to=nose.hole.near((-10, 0, -110)),
                 by=('stud', 2), orient=ID, color='yellow')
    support = model.attach('3004', to=chassis.stud.near((-10, 0, 70)),
                           by=('hole', 0), orient=ID, color='black')
    model.attach('3795', to=support.stud[0], by=('hole', 4),
                 orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
