from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact Shell tanker')
    # Longitudinal frame: front is negative Z.
    chassis = model.add('3832', color='black', pose=spin(UP, 90))
    for z in (-70, 90):
        model.attach('122c01', to=chassis.hole.near((-10, 8, z)),
                     by=('stud', 0), orient=ID, color='black')

    windshield = model.attach('3823', to=chassis.stud.near((-10, 0, -90)),
                              by=('hole', 2), orient=ID, color='trans clear')
    model.attach('4213', to=windshield.open[0], by=('hole', 0),
                 orient=ID, color='white')

    yellow = model.attach('3010', to=chassis.stud.near((-10, 0, 50)),
                          by=('hole', 1), orient=ID, color='yellow')
    shoulders = []
    for x, angle in ((-10, -90), (10, 90)):
        stripe = model.attach('3460', to=yellow.stud.near((3 * x, -24, 50)),
                              by=('hole', 2 if angle == 90 else 5),
                              orient=spin(UP, angle), color='red')
        for z in (40, 120):
            shoulders.append(model.attach(
                '3037', to=stripe.stud.near((3 * x, -32, z - 30)),
                by=('hole', 0 if angle == 90 else 6),
                orient=spin(UP, angle), color='white'))
    model.attach('4032a', to=shoulders[0].stud.near((-10, -56, 50)),
                 by=('hole', 0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
