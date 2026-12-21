from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Big Ben — miniature')
    base = model.add('3033', color='black')
    model.attach('4162p0g', to=base.stud.near((0, 0, -50)), by=('hole', 2), orient=ID, color='black')
    model.attach('3021', to=base.stud.near((-50, 0, -30)), by=('hole', 0), orient=ID, color='dark green')

    # A slim masonry core, clad in long vertical tan ribs.
    core = base
    target = base.stud.near((30, 0, -10))
    for level in range(2):
        for _ in range(2):
            core = model.attach('3005', to=target, by=('hole', 0), orient=ID, color='tan')
            target = core.stud[0]
        core = model.attach('4733', to=target, by=('hole', 0), orient=ID, color='black')
        for index in range(1, 5):
            # Local X runs vertically; the top hole supports each long panel.
            model.attach('3623', to=core.open[index], by=('hole', 2),
                         align=((1, 0, 0), (0, -1, 0)), color='tan')
        target = core.open[0]

    # Four outward-facing clocks around a compact two-by-two belfry.
    floor = model.attach('3022', to=target, by=('tube', 0), orient=ID, color='tan')
    holders = []
    for idx, angle in [(0, 0), (2, 90), (3, 180), (1, 270)]:
        h = model.attach('87087', to=floor.stud[idx], by=('hole', 0),
                         orient=spin(UP, angle), color='white')
        holders.append(h)
        # Shift the round face sideways by half a stud to center it on the tower.
        model.attach('4150p03', to=h.open[0], by=('hole', 1),
                         orient=spin(UP, angle) @ spin((1, 0, 0), 90), color='white')
    roofbase = model.attach('3022', to=holders[0].stud[0], by=('hole', 0), orient=ID, color='tan')
    roof = model.attach('3688', to=roofbase.stud[0], by=('hole', 0), orient=ID, color='dark bluish grey')
    model.attach('59900', to=roof.open[0], by=('tube', 0), orient=ID, color='dark bluish grey')

    # Lower adjoining palace wing, with a pitched roof and corner pinnacles.
    walls = []
    for z in (10, 50):
        w = model.attach('3622', to=base.stud.near((-30, 0, z)), by=('hole', 0), orient=ID, color='tan')
        w = model.attach('3622', to=w.stud[0], by=('hole', 0), orient=ID, color='tan')
        walls.append(w)
    for x in (-30, 10):
        end = model.attach('3005', to=base.stud.near((x, 0, 30)), by=('hole', 0), orient=ID, color='tan')
        model.attach('3005', to=end.stud[0], by=('hole', 0), orient=ID, color='tan')
    cap = model.attach('3021', to=walls[0].stud[0], by=('hole', 0), orient=ID, color='tan')
    back = model.attach('3623', to=walls[1].stud[0], by=('hole', 0), orient=ID, color='tan')
    model.attach('3044b', to=cap.stud[2], by=('hole', 0), orient=ID, color='dark bluish grey')
    for support, index in [(cap, 0), (cap, 4), (back, 0), (back, 2)]:
        model.attach('59900', to=support.stud[index], by=('tube', 0), orient=ID, color='tan')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
