"""An 87-piece compact architectural model of Big Ben."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Big Ben — compact')
    base = model.add('3033', color='black')

    def seated(part, support, target, hole=0, color='tan', orient=ID):
        return model.attach(part, to=support.stud.near(target),
                            by=('hole', hole), orient=orient, color=color)

    # A small display plinth, with the original printed title.
    seated('4162p0g', base, (-70, 0, -50), color='black')
    seated('4162', base, (-70, 0, 50), color='light bluish grey')
    for x in (-90, 90):
        seated('2431', base, (x, 0, -30), color='light bluish grey',
               orient=spin(UP, 90))
    seated('3021', base, (-50, 0, -30), color='dark green',
           orient=spin(UP, 90))
    seated('3021', base, (30, 0, 10), color='dark green')

    # Four stone piers, tied across by the three continuous cornices.
    corners = [(30, -30), (30, -10), (50, -30), (50, -10)]
    supports = [base] * 4
    top = 0
    for course in range(9):
        stem = '3005' if course == 0 else '3062b'
        new_supports = []
        for support, (x, z) in zip(supports, corners):
            # After a band, the receiving connectors are ordinary studs;
            # otherwise the previous round course exposes hollow studs.
            cs = support.open if course in (2, 4, 5, 7, 8) else support.stud
            p = model.attach(stem, to=cs.near((x, top, z)),
                             by=('hole' if course == 0 else 'tube', 0),
                             orient=ID, color='tan')
            new_supports.append(p)
        supports = new_supports
        top -= 24
        if course in (2, 5, 8):
            band = model.attach('3022', to=supports[0].open[0],
                                by=('hole', 0), orient=ID, color='tan')
            supports = [band] * 4
            top -= 8

    floor = seated('3022', supports[0], (30, top, -30))
    # Four outward-facing mounting bricks fill the square chamber.
    mounts = []
    for x, z, yaw in ((30, -30, 0), (50, -30, 90),
                       (50, -10, 180), (30, -10, 270)):
        mounts.append(seated('87087', floor, (x, top - 8, z),
                             color='white', orient=spin(UP, yaw)))
    # Clock local +Z points down the wall, keeping the printed numerals upright.
    for mount in mounts:
        model.attach('4150p03', to=mount.open[0], by=('hole', 1),
                     color='white')
    cap = seated('3022', mounts[0], (30, top - 32, -30))
    crowns = []
    for x, z in corners:
        crowns.append(model.attach('6141', to=cap.stud.near((x, top - 40, z)),
                                   by=('tube', 0), orient=ID,
                                   color='dark bluish grey'))
    beams = []
    for i in (0, 1):
        beams.append(model.attach('3023b', to=crowns[i].stud[0],
                                  by=('hole', 0), orient=ID, color='tan'))
    roof = model.attach('3688', to=beams[0].stud[0], by=('hole', 0),
                        orient=ID, color='dark bluish grey')
    model.attach('59900', to=roof.open[0], by=('tube', 0),
                 orient=ID, color='dark bluish grey')

    # The low palace wing: front and rear walls with common floor plates.
    wing_rear = seated('3021', base, (-30, 0, -30))
    wing_front = seated('3623', base, (-30, 0, 10))
    walls = []
    for support, z in ((wing_rear, -30), (wing_front, 10)):
        low = seated('3622', support, (-30, -8, z))
        mid_a = seated('3004', low, (-30, -32, z))
        mid_b = seated('3005', low, (10, -32, z))
        walls.append((mid_a, mid_b))
    side_low = seated('3005', wing_rear, (-30, -8, -10))
    seated('3005', side_low, (-30, -32, -10))
    middle_rear = seated('3021', walls[0][0], (-30, -56, -30))
    middle_front = seated('3623', walls[1][0], (-30, -56, 10))
    seated('3005', middle_rear, (-30, -64, -10))
    high_rear = seated('3622', middle_rear, (-30, -64, -30))
    high_front = seated('3622', middle_front, (-30, -64, 10))
    roof_rear = seated('3021', high_rear, (-30, -88, -30))
    roof_front = seated('3623', high_front, (-30, -88, 10))
    for support, z in ((roof_rear, -30), (roof_front, 10)):
        for x in (-30, 10):
            model.attach('59900', to=support.stud.near((x, -96, z)),
                         by=('tube', 0), orient=ID, color='tan')
    seated('3044b', roof_rear, (-10, -96, -30), color='dark bluish grey')
    seated('3070b', roof_front, (-10, -96, 10), color='dark bluish grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
