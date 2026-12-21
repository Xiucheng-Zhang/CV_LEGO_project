from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Town hall')
    turn = spin(UP, 90)
    base = model.add('3036', pose=turn, color='black')

    # Two stone foundation walls support the colonnade and tan side walls.
    foundations = []
    sides = []
    for x in (-30, 30):
        foundation = model.attach('3622', to=base.stud.near((x, 0, -10)),
                                  by=('hole', 0), orient=turn,
                                  color='light bluish grey')
        foundations.append(foundation)
        lower = model.attach('3003' if x < 0 else '3004',
                             to=foundation.stud.near((x, -24, 10)),
                             by=('hole', 0), orient=ID if x < 0 else turn, color='tan')
        upper = model.attach('3004', to=lower.stud[0], by=('hole', 0),
                             orient=turn, color='tan')
        sides.append(upper)

    model.attach('15332', to=foundations[0].stud.near((-30, -24, -10)),
                 by=('hole', 0), orient=ID, color='white')

    roofs = []
    for index, side in enumerate(sides):
        roof = model.attach('3021', to=side.stud[0], by=('hole', 3 if index == 0 else 2),
                            orient=turn, color='white')
        roofs.append(roof)

    # A two-stud clock tower bridges the roof plates.
    tower = model.attach('3003', to=roofs[0].stud.near((-10, -80, 10)),
                         by=('hole', 0), orient=ID, color='tan')
    clock_wall = model.attach('11211', to=tower.stud[0], by=('hole', 0),
                              orient=ID, color='tan')
    model.attach('3004', to=tower.stud[1], by=('hole', 0),
                 orient=ID, color='tan')
    model.attach('30367b', to=clock_wall.stud[0], by=('hole', 0),
                 orient=ID, color='light bluish grey')
    model.attach('4150p03', to=clock_wall.open[0], by=('hole', 2),
                 orient=spin((1, 0, 0), 90), color='white')

    for roof, x in zip(roofs, (-30, 30)):
        for z in (10, 30):
            model.attach('54200', to=roof.stud.near((x, -80, z)),
                         by=('hole', 0), orient=spin(UP, -90 if x < 0 else 90),
                         color='sand green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
