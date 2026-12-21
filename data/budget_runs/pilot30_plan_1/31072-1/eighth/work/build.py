from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_formula_racer')
    chassis = model.add('3795', color='bright light orange', pose=spin(UP, 90))
    front_beam = None
    for end in (-1, 1):
        # A longitudinal bearing beam underneath each end of the chassis.
        beam = model.attach(
            '3701', to=chassis.hole.near((10, 8, end * 30)),
            by=('open', 2 if end == -1 else 1),
            orient=spin(UP, 90), color='dark bluish grey')
        if end == -1:
            front_beam = beam
        axle = model.attach(
            '44294', to=beam.socket.near((10, 18, end * 60)),
            by=('axle', 0), orient=ID, slide=-10,
            color='light bluish grey')
        for side in (-1, 1):
            rim = model.attach(
                '55982', to=axle.axle[0], by=('cross', 0),
                orient=spin(UP, 90 * side), slide=-50 * side,
                color='white')
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')
    model.attach('93589', to=front_beam.open.near((10, 8, -70)),
                 by=('hole', 8), orient=ID, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
