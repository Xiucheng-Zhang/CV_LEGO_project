"""A nineteen-piece miniature of the Bricktober town hall."""
from brickagent import Assembly, ID, UP, spin, move


def build():
    model = Assembly('Town hall')
    turn = spin(UP, 90)
    base = model.add('3036', color='black', pose=move(0, 0, -20) @ turn)

    facade = model.attach('15332', to=base.stud.near((-30, 0, -10)),
                          by=('hole', 0), orient=ID, color='white')
    # Broad lower masonry closes the rear; the remaining opening is a doorway.
    lower_left = model.attach('3003', to=base.stud.near((-30, 0, 10)),
                              by=('hole', 0), orient=ID, color='tan')
    lower_right = model.attach('3004', to=base.stud.near((10, 0, 30)),
                               by=('hole', 0), orient=ID, color='tan')
    model.attach('3005', to=base.stud.near((30, 0, 10)),
                 by=('hole', 0), orient=ID, color='tan')
    walls = []
    for lower, x, source_hole in ((lower_left, -30, 0), (lower_right, 30, 1)):
        upper = model.attach('3004', to=lower.stud.near((x, -24, 10 if x < 0 else 30)),
                             by=('hole', source_hole), orient=turn, color='tan')
        walls.append(upper)

    roofs = []
    for side, wall in enumerate(walls):
        roof = model.attach('3021', to=wall.stud.near((wall.stud[0].at[0], -48, 30)),
                            by=('hole', 5 if side == 0 else 4), orient=turn, color='white')
        roofs.append(roof)

    for roof, x in zip(roofs, (-30, 30)):
        for z in (-10, 30):
            model.attach('54200', to=roof.stud.near((x, -56, z)),
                         by=('hole', 0), orient=ID if z == -10 else spin(UP, 180),
                         color='sand green')

    tower = model.attach('3003', to=roofs[0].stud.near((-10, -56, 10)),
                         by=('hole', 0), orient=ID, color='tan')
    clock_mount = model.attach('11211', to=tower.stud[0],
                               by=('hole', 0), orient=ID, color='tan')
    model.attach('3004', to=tower.stud[1],
                 by=('hole', 0), orient=ID, color='tan')
    model.attach('30367b', to=clock_mount.stud[0],
                 by=('hole', 0), orient=ID, color='light bluish grey')
    # Match the original upright clock orientation on the front of the tower.
    model.attach('4150p03', to=clock_mount.open[0],
                 by=('hole', 0), orient=spin((1, 1, 1), 120), color='white')
    model.attach('64644', to=base.stud.near((-50, 0, -90)),
                 by=('tube', 0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
