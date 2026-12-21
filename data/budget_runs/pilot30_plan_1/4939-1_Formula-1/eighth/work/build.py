from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_formula_one')
    body = model.add('3034', pose=spin(UP, 90), color='yellow')
    # Four outward facing pins under the two-stud-wide longitudinal chassis.
    for side in (-1, 1):
        orientation = spin(UP, 90 * side)
        for longitudinal in (-60, 20):
            target = body.hole.near((10 * side, 8, longitudinal - 10))
            # Match a stud to the chosen underside hole; choose the
            # source endpoint by its rotated position to keep each axle centered.
            source_index = 1 if side == -1 else 0
            mount = model.attach('2458', to=target, by=('stud', source_index), orient=orientation, color='light bluish grey')
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0), orient=orientation, slide=11, color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    nose = model.attach('3298', to=body.stud.near((-10, 0, -70)), by=('hole', 2), orient=ID, color='yellow')
    model.attach('3666', to=nose.hole[0], by=('stud', 2), orient=ID, color='yellow')
    model.attach('3068b', to=body.stud.near((-10, 0, 10)), by=('hole', 0), orient=ID, color='dark red')
    model.attach('3010', to=body.stud.near((-10, 0, 70)), by=('hole', 1), orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
