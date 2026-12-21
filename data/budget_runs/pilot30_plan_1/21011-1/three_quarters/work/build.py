"""A reduced Brandenburg Gate, built entirely from the supplied inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')

    def put(stem, x, y, z, color='tan', angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Interlocked two-layer display plinth; original labeled perimeter.
    for s in (-1, 1):
        put('2445', s*260, 0, 0, 'black', 90)
        for z in (-100, 100):
            put('2445', s*120, 0, z, 'black')
            put('3069b', s*100, -8, z+(-10 if z<0 else 10), 'black')
            put('4162', s*200, -8, z+(-10 if z<0 else 10), 'black')
        put('2445', s*120, 0, 0, 'black')
        put('3069b', s*270, -8, -s*80, 'black', 90)
        put('4162', s*270, -8, s*20, 'black', 90)
        put('3033', s*200, -8, 0, 'dark bluish grey', 90)
        put('3030', s*100, -8, 0, 'dark bluish grey', 90)
    put('3033', 0, -8, 0, 'dark bluish grey', 90)
    put('4162', 0, -8, 110, 'black')
    put('4162p07', 0, -8, -110, 'black')

    # Smooth central walkway between the six piers.
    for x in (-90,-50,50,90):
        put('6636',x,-16,40,'light bluish grey',90)
    for x in (-180,180):
        put('6636',x,-16,90,'light bluish grey')
    for z in (0,40,80):
        put('3068b',0,-16,z,'light bluish grey')

    # Six piers, each with front and back round columns and a connecting wall.
    xs = (-110, -70, -30, 30, 70, 110)
    for x in xs:
        put('3666', x, -16, 40, 'light bluish grey', 90)
        foot = put('3710', x, -24, 40, 'light bluish grey', 90)
        wall = model.attach('3245a', to=foot.stud.near((x,-24,30)),
                            by=('hole', 0), orient=spin(UP,90), color='tan')
        # Use exact intended wall placement: source hole[0] is at z=-10 after rotation.
        # Wall is centered between the front and rear column lines.
        model.attach('3245a', to=wall.stud[0], by=('hole',0), orient=spin(UP,90), color='tan')
        for z in (10,70):
            support=foot.stud.near((x,-24,z))
            for _ in range(4):
                col=model.attach('3062b', to=support, by=('tube',0), orient=ID, color='tan')
                support=col.open[0]

    # Broad continuous lintel and a simplified dentil cornice.
    for x in (-60,60):
        for z in (20,60):
            put('3795', x,-128,z)
    put('3795',0,-136,40,'black')  # concealed cross-bond
    for x in (-90,90):
        put('3021',x,-136,40)
    for x in xs:
        for z in (10,70):
            put('6141',x,-136,z)
    for x in (-60,60):
        put('2456',x,-160,40)
    for z in (10,70):
        put('3460',0,-144,z)
        for x in (-100,100):
            put('3069b',x,-144,z)
    # A small central arcade and stepped rear attic under the green crown.
    for x in (-30,-10,10,30):
        for y in (-152,-160):
            put('6141',x,y,10)
    for x in (-50,50):
        put('3024',x,-152,10)
        put('3070b',x,-160,10)
    for x in (-70,70):
        put('3070b',x,-152,10)
        put('3070b',x,-152,70)
    for x in (-30,30):
        put('3623',x,-152,70)
    put('3710',0,-160,70)
    for x in (-50,50):
        put('3070b',x,-160,70)

    # Green attic coping, with a central gray quadriga.
    for x in (-110,-90,-70,-50,50,70,90,110):
        put('3069b',x,-168,40,'sand green',90)
    for x in (-20,20):
        put('3069b',x,-168,10,'sand green')
    for x in (-30,30):
        put('3069b',x,-168,60,'sand green',90)
        put('6141',x,-168,30,'light bluish grey')
    put('3069b',0,-168,70,'sand green')
    put('4623',0,-168,30,'light bluish grey',180)
    model.add('4733', color='light bluish grey',
              pose=Pose((0,0,-1, -1,0,0, 0,1,0), (0,-182,42)))
    put('6141',0,-200,52,'light bluish grey',90)
    model.add('6141',color='light bluish grey',
              pose=Pose((0,-1,0, 0,0,-1, 1,0,0), (18,-182,52)))
    model.add('6141',color='light bluish grey',
              pose=Pose((0,1,0, 0,0,1, 1,0,0), (-18,-182,52)))
    for x,ang in ((-30,165),(-10,180),(10,180),(30,195)):
        put('4599a',x,-192,30,'light bluish grey',ang)

    # Two smaller open colonnades, each with a complete pitched green roof.
    for cx in (-180,180):
        for dx in (-40,0,40):
            put('3020',cx+dx,-16,40,'light bluish grey',90)
        for z in (10,70):
            put('30055',cx,-64,z)
        for dx in (-50,50):
            put('30055',cx+dx,-64,40,angle=90)
        for z in (20,60):
            put('3795',cx,-72,z)
        put('3795',cx,-80,40)
        for dx in (-50,-30,-10,10,30,50):
            for z,y,ang in ((10,-72,0),(30,-80,0),(50,-80,180),(70,-72,180)):
                put('54200',cx+dx,y,z,'sand green',ang)
        # Narrow colonnaded annex gives each wing its intersecting roof outline.
        put('3020',cx,-16,-40,'light bluish grey',90)
        for dx in (-10,10):
            put('30055',cx+dx,-64,-40,angle=90)
        put('3020',cx,-72,-40,angle=90)
        for z in (-70,-50,-30,-10):
            put('54200',cx-10,-72,z,'sand green',270)
            put('54200',cx+10,-72,z,'sand green',90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
