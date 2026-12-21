from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Pizza restaurant — 27 pieces')
    base = model.add('3036', color='black', pose=spin(UP, 90))

    def on(part, target, point, by, color, orient=ID):
        return model.attach(part, to=target.stud.near(point), by=by,
                            orient=orient, color=color)

    walls = []
    for x in (-50, 50):
        sill = on('3710', base, (x, 0, 10), ('hole', 0), 'red', spin(UP, 90))
        wall = model.attach('15533', to=sill.stud[0], by=('hole', 0),
                            orient=spin(UP, 90), color='medium nougat')
        walls.append(wall)
    for x in (-30, -10):
        on('3005', base, (x, 0, 10), ('hole', 0), 'trans clear')

    front_floor = on('3795', walls[0], (-50, -32, 10), ('hole', 0), 'light bluish grey')
    back_floor = on('3795', walls[0], (-50, -32, 50), ('hole', 0), 'light bluish grey')

    uppers = []
    for x in (-50, 50):
        lower = on('98283', front_floor, (x, -40, 30), ('hole', 0), 'medium nougat', spin(UP, 90))
        upper = model.attach('98283', to=lower.stud[0], by=('hole', 0),
                             orient=spin(UP, 90), color='medium nougat')
        uppers.append(upper)
    rear_lower = on('98283', back_floor, (-10, -40, 70), ('hole', 0), 'medium nougat')
    rear_upper = model.attach('98283', to=rear_lower.stud[0], by=('hole', 0),
                              orient=ID, color='medium nougat')
    # Place the upper window beside the sign so it remains visible.
    on('3005', front_floor, (10, -40, 30), ('hole', 0), 'trans clear')
    roof = on('3795', uppers[0], (-50, -88, 30), ('hole', 0), 'light bluish grey')
    sign = model.attach('11211', to=roof.hole.near((-30, -88, 30)),
                        by=('stud', 0), orient=ID, color='red')
    on('3666', rear_upper, (-10, -88, 70), ('hole', 2), 'light bluish grey')

    fascia = on('3710', front_floor, (-50, -40, 10), ('hole', 0), 'red')
    for i, color in enumerate(('green', 'white', 'red', 'green')):
        model.attach('11477', to=fascia.stud[i], by=('hole', 0), orient=ID, color=color)

    model.attach('4150p02', to=sign.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='yellow')
    pole = on('64644', base, (-30, 0, -50), ('tube', 0), 'black')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
