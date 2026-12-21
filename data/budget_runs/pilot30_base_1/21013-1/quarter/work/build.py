"""A compact Big Ben, using only the original set's inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Big Ben compact')
    def put(part, x, y, z, color='tan', rot=ID):
        return m.add(part, pose=move(x, y, z) @ rot, color=color)
    # One display plinth, with its printed name and a patch of lawn.
    put('3033', 0, 0, 0, 'black')
    put('4162p0g', 0, -8, -50, 'black')
    put('4162', 0, -8, 50, 'black')
    for x in (-90, 90):
        put('2431', x, -8, 0, 'light bluish grey', spin(UP,90))
    for x in (-90,90):
        put('3070b', x, -8, -50, 'dark bluish grey')
        put('3070b', x, -8, 50, 'dark bluish grey')
    put('3021', -50, -8, -20, 'dark green')
    # Shaft: a solid lower stage supports fluted stonework. Thin courses tie
    # all four columns together at each second storey.
    top = 0
    for level in range(7):
        top -= 24
        if level < 2:
            for z in (-30,-10):
                put('3004',40,top,z)
        else:
            for x in (30,50):
                for z in (-30,-10):
                    put('3062b',x,top,z)
        if level in (1,3,5,6):
            top -= 8
            for z in (-30,-10):
                put('3023b', 40, top, z)
    # Four outward-facing clock mounts, each hidden behind a tan clock frame.
    top -= 24
    for x,z,angle in ((30,-30,0),(50,-30,90),(50,-10,180),(30,-10,-90)):
        put('87087', x, top, z, 'white', spin(UP,angle))
    for angle in (0,90,180,270):
        r = spin(UP,angle)
        # The face plate is offset vertically to meet a corner underside hole.
        face = move(40,top,-20) @ r @ move(0,0,-28) @ spin((1,0,0),90)
        m.add('3022', pose=face, color='tan')
        m.add('4150p03', pose=move(40,top,-20) @ r @ move(0,0,-36) @ spin((1,0,0),90), color='white')
    # Cornice and steep spire.
    crown = put('3022',40,top-8,-20)
    for x in (30,50):
        for z in (-30,-10):
            put('3062b',x,top-32,z)
            put('6141',x,top-40,z,'dark bluish grey')
    roof = put('3688',40,top-88,-20,'dark bluish grey')
    m.attach('59900',to=roof.open[0],by=('tube',0),orient=ID,color='dark bluish grey')
    # Low adjoining palace wing, with masonry bays and four roof ridges.
    for y in (-24,-48):
        for z in (10,30):
            put('3622',-10,y,z)
            put('3005',30,y,z)
    for x in (-30,-10,10,30):
        for z in (10,30):
            put('3062b',x,-72,z)
    put('3021',-10,-80,20)
    put('3023b',30,-80,20,rot=spin(UP,90))
    for x in (-30,-10,10,30):
        put('3044b',x,-104,20,'dark bluish grey')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
