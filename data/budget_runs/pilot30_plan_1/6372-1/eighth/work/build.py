from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Garden cottage')
    lawn = model.add('3857', color='green')

    def ground(part, x, z, color, by=('hole', 0), orient=ID):
        return model.attach(part, to=lawn.stud.near((x, 0, z)),
                            by=by, orient=orient, color=color)

    sill = ground('3008', -70, -30, 'blue')
    windows = [model.attach('4347c01', to=sill.stud[i], by=('hole', 0),
                            orient=ID, color='yellow') for i in (0, 4)]
    beam = model.attach('3008', to=windows[0].stud[0], by=('hole', 0),
                        orient=ID, color='blue')
    piers = []
    for i in (0, 7):
        lower = model.attach('3009', to=beam.stud[i], by=('hole', 0),
                             orient=spin(UP, 90), color='blue')
        piers.append(model.attach('3009', to=lower.stud[0], by=('hole', 0),
                                  orient=spin(UP, 90), color='blue'))
    for i in (1, 3, 5):
        model.attach('3081bc01', to=beam.stud[i], by=('hole', 0),
                     orient=ID, color='yellow')

    roof = []
    for i, pier in enumerate(piers):
        # The back row of the first course sits on the upper facade.
        source_hole = 2 if i == 0 else 11
        slope = model.attach('3297', to=pier.stud[0], by=('hole', source_hole),
                             orient=ID, color='red')
        for _ in range(2):
            slope = model.attach('3297', to=slope.stud[0], by=('hole', 0),
                                 orient=ID, color='red')
        roof.append(slope)
    chimney = model.attach('3003', to=roof[1].stud[2], by=('hole', 0),
                           orient=ID, color='red')
    model.attach('3062b', to=chimney.stud[0], by=('tube', 0), color='black')

    door = ground('3861c', -230, -30, 'yellow', by=('tube', 0),
                  orient=spin(UP, -90))
    entrance_beam = model.attach('3008', to=door.open[0], by=('hole', 1),
                                 orient=ID, color='blue')
    model.attach('3033', to=entrance_beam.stud[0], by=('hole', 7),
                 orient=ID, color='red')

    pole = ground('3957a', 210, 10, 'light grey', by=('tube', 0))
    model.attach('3960p04', to=pole.bar[0], by=('cross', 0),
                 orient=ID, slide=40, color='white')
    ground('4079', 230, -90, 'white')
    pedestal = ground('3003', 130, -70, 'white')
    model.attach('3031', to=pedestal.stud[0], by=('hole', 5), orient=ID, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
