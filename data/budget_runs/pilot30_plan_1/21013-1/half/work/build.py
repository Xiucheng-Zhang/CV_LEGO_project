"""A reduced-piece Big Ben and palace wing, using only the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Big Ben — reduced')

    def add(part, x, y, z, color='tan', orient=ID):
        return model.add(part, pose=move(x, y, z) @ orient, color=color)

    quarter = spin(UP, 90)
    # Original-sized framed display base. Its long border tiles bridge the seam.
    for x in (-60, 60):
        add('3033', x, 0, 0, 'black', quarter)
    for z, part in [(-90, '4162p0g'), (90, '4162')]:
        add(part, 0, -8, z, 'black')
        for x in (-100, 100):
            add('3069b', x, -8, z, 'black')
    for x in (-110, 110):
        add('4162', x, -8, 0, 'black', quarter)
    add('4162', 0, -8, -70, 'light bluish grey')
    for x in (-90, 90):
        add('4162', x, -8, 0, 'light bluish grey', quarter)
    add('2431', -70, -8, -20, 'light bluish grey', quarter)
    add('2431', -20, -8, 10, 'light bluish grey')
    for x in (-40, 0):
        add('3021', x, -8, -30, 'dark green', quarter)

    # The foundations use the same odd-X stud grid as the base plates.
    base_add = add
    def add(part, x, y, z, color='tan', orient=ID):
        return base_add(part, x+10, y, z, color, orient)

    # A complete 3x3 ledge. Alternate its seam to tie the masonry together.
    def tower_floor(y, alternate=False):
        dz = 10 if alternate else -10
        add('3021', 40, y, -10+dz)
        add('3623', 40, y, -10-2*dz)

    # Attach tall recessed grille windows to outward-facing side studs.
    # Native grille X is vertical in each orientation.
    grille_front = spin((0,0,1), 90) @ spin((1,0,0), 90)
    def window(holder, idx, orient):
        return model.attach('2412b', to=holder.open[idx], by=('hole', 0),
                            orient=orient, color='tan')

    tower_floor(-8)
    for level in range(4):
        floor = -8 - level*56
        for x in (20,60):
            for z in (-30,10):
                add('3062b',x,floor-24,z)
                add('3062b',x,floor-48,z)
        add('3005',40,floor-24,-10)
        core = add('4733',40,floor-48,-10,'black')
        for idx, angle in [(2,0),(4,90),(3,180),(1,270)]:
            window(core, idx, spin(UP,angle) @ grille_front)
        tower_floor(floor-56, level%2==0)

    # Clock chamber: four correctly oriented printed dials on tan square frames.
    floor = -232
    for x in (20,60):
        for z in (-30,10):
            add('3005',x,floor-24,z)
    for x,z,angle in [(40,-30,0),(60,-10,90),(40,10,180),(20,-10,270)]:
        holder=add('87087',x,floor-24,z,'white',spin(UP,angle))
        face_rot=spin(UP,angle) @ spin((1,0,0),90)
        backing=model.attach('3022',to=holder.open[0],by=('tube',0),orient=face_rot,color='tan')
        model.attach('4150p03',to=backing.stud[0],by=('hole',0),orient=face_rot,color='white')
    tower_floor(-264,True)

    # Stepped gray crown and steep pointed roof, centered via the tube connection.
    add('3623',40,-272,-10,'dark bluish grey',quarter)
    for x in (20,60):
        add('3024',x,-272,-10,'dark bluish grey')
        for z in (-30,10):
            add('6141',x,-272,z,'dark bluish grey')
    center=add('3024',40,-280,-10,'black')
    neck=model.attach('3022',to=center.stud[0],by=('tube',0),orient=ID,color='tan')
    roof=model.attach('3688',to=neck.stud[0],by=('hole',0),orient=ID,color='dark bluish grey')
    model.attach('59900',to=roof.open[0],by=('tube',0),orient=ID,color='dark bluish grey')

    # Palace wing: 5x3 plan, two stories, with two window bays on each long side.
    def wing_floor(y):
        for x in (-30,10):
            add('3021',x,y,50,'tan',quarter)
        add('3623',40,y,50,'tan',quarter)
    wing_floor(-8)
    for level in range(2):
        floor=-8-level*56
        for x in (-40,0,40):
            for z in (30,70):
                add('3062b',x,floor-24,z)
                add('3062b',x,floor-48,z)
        for bay,x in enumerate((-20,20)):
            add('3005',x,floor-24,50)
            if level==0 and bay==0:
                core=add('4733',x,floor-48,50,'black')
                window(core,2,grille_front)
                window(core,3,spin(UP,180) @ grille_front)
            else:
                core=add('47905',x,floor-48,50,'light bluish grey')
                window(core,0,grille_front)
                window(core,1,spin(UP,180) @ grille_front)
        # Close the exposed palace end, with a window on its upper story.
        add('3005',40,floor-24,50)
        if level == 1:
            end=add('87087',40,floor-48,50,'white',quarter)
            window(end,0,spin(UP,90) @ grille_front)
        else:
            add('3005',40,floor-48,50)
        wing_floor(floor-56)
    for x in (-30,10):
        for z in (30,50):
            add('3044b',x,-144,z,'dark bluish grey',quarter)
    for x,z in [(-40,70),(0,70),(40,70)]:
        add('59900',x,-144,z)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
