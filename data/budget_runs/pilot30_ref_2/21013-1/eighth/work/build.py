"""A compact, 44-piece interpretation of the Big Ben architecture model."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Big Ben — compact')
    base = model.add('3033', color='black')

    def on(stem, support, point, hole=0, color='tan', orient=ID):
        connectors = list(support.stud) + list(support.open)
        target = min(connectors, key=lambda c: sum((a-b)**2 for a,b in zip(c.at, point)))
        return model.attach(stem, to=target,
                            by=('tube' if stem == '3062b' else 'hole', hole),
                            orient=orient, color=color)

    # A six-course square shaft, bonded across its first two courses.
    supports = [base]
    for level in range(6):
        y = -24 * level - (8 if level >= 4 else 0)
        if level == 4:
            belt = on('3022', supports[0], (30,-96,-30))
            supports = [belt]
        new = []
        if level < 2:
            for z in (-30, -10):
                new.append(on('3004', supports[0] if level == 0 else supports[len(new)],
                              (30, y, z)))
        else:
            for x in (30, 50):
                for z in (-30, -10):
                    below = min(supports, key=lambda p: min(sum((a-b)**2 for a,b in zip(s.at,(x,y,z))) for s in list(p.stud) + list(p.open)))
                    new.append(on('3062b', below, (x,y,z)))
        supports = new

    # Four outward-facing white mounting bricks hold the original printed clocks.
    mounts = []
    for x,z,angle in [(30,-30,0),(50,-30,90),(50,-10,180),(30,-10,270)]:
        below = min(supports, key=lambda p: sum((a-b)**2 for a,b in zip(p.open[0].at,(x,-152,z))))
        mounts.append(on('87087', below, (x,-152,z), color='white', orient=spin(UP,angle)))
    # Clock artwork is kept upright by these explicit face orientations.
    for mount, angle in zip(mounts, (0,90,180,270)):
        orientation = spin(UP,angle) @ spin((1,0,0),90)
        model.attach('4150p03', to=mount.open[0], by=('hole',1), orient=orientation, color='white')
    cap = on('3022', mounts[0], (30,-176,-30))
    roof = on('3688', cap, (30,-184,-30), color='dark bluish grey')
    model.attach('59900', to=roof.open[0], by=('tube',0), orient=ID, color='dark bluish grey')

    # The adjoining two-storey wing and its gray pitched roof / tan pinnacles.
    rows=[]
    for z in (10,30):
        low = on('3622', base, (-30,0,z))
        rows.append(on('3622', low, (-30,-24,z)))
    wing = on('3021', rows[0], (-30,-48,10))
    for x in (-30,-10):
        on('3044b', wing, (x,-56,10), color='dark bluish grey')
    for z in (10,30):
        model.attach('59900', to=wing.stud.near((10,-56,z)), by=('tube',0), orient=ID, color='tan')

    on('3021', base, (-70,0,-30), color='dark green')
    on('4162p0g', base, (-70,0,50), color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
