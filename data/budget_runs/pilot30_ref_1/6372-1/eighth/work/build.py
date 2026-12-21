from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Town house — 28 pieces')
    base = model.add('3857', color='green')

    def on_base(stem, x, z, color, by=('hole', 0), orient=ID):
        return model.attach(stem, to=base.stud.near((x, 0, z)), by=by,
                            orient=orient, color=color)

    # Tall glazed front and the blue side wall share a single upstairs floor.
    left = on_base('4347c01', -90, 30, 'yellow')
    on_base('4347c01', -10, 30, 'yellow')
    wall = on_base('3009', -110, 30, 'blue', orient=spin(UP, 90))
    for _ in range(4):
        wall = model.attach('3009', to=wall.stud[0], by=('hole', 0),
                            orient=spin(UP, 90), color='blue')
    floor = model.attach('3028', to=left.stud[0], by=('hole', 6),
                         orient=ID, color='blue')

    # A lower red eave frames the windows, with two rising courses above.
    eaves = []
    for x in (-80, 0, 80):
        eaves.append(model.attach('3297', to=floor.stud.near((x - 30, -128, 30)),
                                  by=('hole', 2), orient=ID, color='red'))
    upper = []
    for x in (-50, -10, 30):
        support = min(eaves, key=lambda e: abs(e.stud.near((x, -152, 30)).at[0] - x))
        upper.append(model.attach('3081bc01', to=support.stud.near((x, -152, 30)),
                                  by=('hole', 0), orient=ID, color='yellow'))
    roof_supports = ((upper[0].open[0], 9),
                     (upper[1].open[0], 3),
                     (upper[2].open[1], 0))
    for column, (support, hole) in enumerate(roof_supports):
        roof = model.attach('3297', to=support, by=('hole', hole),
                            orient=ID, color='red')
        roof = model.attach('3297', to=roof.stud[0], by=('hole', 0),
                            orient=ID, color='red')
        if column == 2:
            chimney = model.attach('3003', to=roof.stud[2], by=('hole', 1),
                                   orient=ID, color='red')
            model.attach('3062b', to=chimney.stud[3], by=('tube', 0),
                         orient=ID, color='black')

    # Flat-roofed entrance wing.
    door = on_base('3861c', -190, 70, 'yellow', by=('tube', 0),
                   orient=spin(UP, 90))
    model.attach('3033', to=door.open[0], by=('hole', 37),
                 orient=ID, color='red')

    # Terrace furniture and the original striped parasol.
    pole = on_base('3957a', 270, 110, 'light grey', by=('tube', 0))
    model.attach('3960p04', to=pole.bar[0], by=('cross', 0),
                 orient=ID, slide=40, color='white')
    on_base('4079', 230, 30, 'white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
