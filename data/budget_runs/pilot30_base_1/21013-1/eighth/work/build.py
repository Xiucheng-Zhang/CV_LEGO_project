"""A compact Big Ben, retaining the four clocks and Gothic roofline."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Big Ben miniature')
    base = model.add('3033', color='black')
    model.attach('4162p0g', to=base.stud.near((10, 0, -50)),
                 by=('hole', 3), orient=ID, color='black')
    model.attach('3021', to=base.stud.near((-50, 0, -30)),
                 by=('hole', 0), orient=ID, color='dark green')

    # A narrow structural core supports four ribbed facades on each storey.
    support = base.stud.near((50, 0, -10))
    for _ in range(3):
        foot = model.attach('3005', to=support, by=('hole', 0),
                            orient=ID, color='tan')
        core = model.attach('4733', to=foot.stud[0], by=('hole', 0),
                            orient=ID, color='black')
        for angle, side in [(0, 2), (90, 4), (180, 3), (270, 1)]:
            orientation = spin(UP, angle) @ spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
            model.attach('2412b', to=core.open[side], by=('hole', 0),
                         orient=orientation, color='tan')
        support = core.open[0]

    clock_floor = model.attach('3022', to=support, by=('tube', 0), orient=ID, color='tan')
    clock_holders = []
    for angle, index in [(0, 0), (90, 2), (180, 3), (270, 1)]:
        holder = model.attach('87087', to=clock_floor.stud[index], by=('hole', 0),
                              orient=spin(UP, angle), color='white')
        orientation = spin(UP, angle) @ spin((1, 0, 0), 90)
        model.attach('4150p03', to=holder.open[0], by=('hole', 1),
                     orient=orientation, color='white')
        clock_holders.append(holder)
    roof = model.attach('3688', to=clock_holders[0].stud[0], by=('hole', 0),
                        orient=ID, color='dark bluish grey')
    model.attach('59900', to=roof.open[0], by=('tube', 0), orient=ID, color='dark bluish grey')

    # Lower wing, with a pitched roof and a pair of small corner pinnacles.
    foundation = []
    for x in (-10, 10, 30):
        foundation.append(model.attach('3004', to=base.stud.near((x, 0, 10)),
                                       by=('hole', 0), orient=spin(UP, 90), color='tan'))
    wall_tops = []
    for z in (10, 30):
        wall = model.attach('3622', to=foundation[0].stud.near((-10, -24, z)),
                            by=('hole', 0), orient=ID, color='tan')
        wall = model.attach('3622', to=wall.stud[0], by=('hole', 0), orient=ID, color='tan')
        wall_tops.append(wall)
    cap = model.attach('3021', to=wall_tops[0].stud[0], by=('hole', 0), orient=ID, color='tan')
    for column in (1, 2):
        model.attach('3044b', to=cap.stud[column * 2], by=('hole', 0), orient=ID,
                     color='dark bluish grey')
    for i in (0, 1):
        model.attach('59900', to=cap.stud[i], by=('tube', 0), orient=ID, color='tan')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
