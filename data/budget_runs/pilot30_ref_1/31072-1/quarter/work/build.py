from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Extreme Engines — 28 piece racer')
    quarter = spin(UP, 90)
    half = spin(UP, 180)
    chassis = model.add('4282', pose=quarter, color='light bluish grey')

    # Two bearings carry the original full-size wheels and axles.
    bearings = []
    for stem, z, source in [('3700', -80, 2), ('3701', 140, 6)]:
        bearing = model.attach(stem, to=chassis.stud.near((-10, 0, z - (10 if stem == '3700' else 30))),
                               by=('hole', source), orient=quarter, color='dark bluish grey')
        bearings.append(bearing)
        axle = model.attach('44294', to=bearing.socket[0 if stem == '3700' else 2],
                            by=('axle', 0), orient=ID, slide=10, color='light bluish grey')
        for side in (-1, 1):
            rim = model.attach('55982', to=axle.axle[0], by=('cross', 0),
                               orient=spin(UP, 90 * side), slide=-50 * side, color='white')
            model.attach('89201', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    front = model.attach('3795', to=chassis.stud.near((-10, 0, -150)),
                         by=('hole', 5), orient=ID, color='bright light orange')
    nose_support = model.attach('11215', to=bearings[0].open.near((-10, -24, -70)),
                                by=('hole', 2), orient=half, color='white')
    nose = model.attach('93589', to=nose_support.stud.near((-10, -32, -90)),
                        by=('hole', 0), orient=ID, color='white')
    model.attach('24299', to=nose.stud[0], by=('hole', 0),
                 orient=quarter, color='dark azure')
    model.attach('24307', to=nose.stud[1], by=('hole', 0),
                 orient=spin(UP, -90), color='dark azure')

    deck = model.attach('3795', to=chassis.stud.near((-10, 0, 50)),
                         by=('hole', 4), orient=ID, color='bright light orange')
    for side in (-1, 1):
        model.attach('61678', to=deck.stud.near((side * 50, -8, 50)),
                     by=('hole', 2), orient=ID, color='dark azure')

    engine_deck = model.attach('11215', to=deck.stud.near((-10, -8, 50)),
                               by=('hole', 4), orient=ID, color='white')
    model.attach('50943', to=engine_deck.stud[0], by=('hole', 0),
                 orient=ID, color='pearl silver')
    model.attach('30350b', to=nose_support.stud.near((-10, -32, -70)),
                 by=('hole', 0), orient=ID, color='white')

    # The rear wing stands vertically on one compact sideways-stud bracket.
    pedestal = model.attach('99206', to=engine_deck.stud[5],
                             by=('hole', 1), orient=half, color='white')
    upright = spin((1, 0, 0), -90)
    spoiler = model.attach('47759', to=pedestal.open[0], by=('hole', 4),
                           orient=upright, color='white')
    model.attach('24299', to=spoiler.hole[2], by=('stud', 0),
                 orient=upright @ half, color='dark azure')
    model.attach('24307', to=spoiler.hole[5], by=('stud', 0),
                 orient=upright @ half, color='dark azure')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
