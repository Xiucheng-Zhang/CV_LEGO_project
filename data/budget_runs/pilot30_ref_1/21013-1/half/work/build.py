"""A reduced-piece architectural model of Big Ben."""
from brickagent import Assembly, ID, Pose, move, spin, UP


def build():
    model = Assembly('Big Ben — reduced')

    def add(part, x, y, z, color='tan', turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Two base slabs, tied together by the paving and the name plaque.
    for x in (-60, 60):
        add('3033', x, -8, 0, 'black', 90)
    add('4162p0g', 0, -16, -90, 'black')
    add('4162', 0, -16, -70, 'light bluish grey')
    for x in (-90, 90):
        add('4162', x, -16, 0, 'light bluish grey', 90)
    for x in (-20, -60):
        add('3021', x, -16, -30, 'dark green', 90)
    add('2431', -40, -16, 10, 'light bluish grey')

    # Jumper plates align the architectural grid with the plinth.
    for x, z in [(60,-50),(-60,30),(-20,30),(20,70)]:
        add('3794b', x, -16, z, 'light bluish grey')

    def tower_floor(y, reverse=False):
        add('3021',40,y,-20 if reverse else -40)
        add('3623',40,y,-50 if reverse else -10)

    tower_floor(-24)
    for x in (-50,-10,30):
        add('3021',x,-24,50,turn=90)

    # Five full-height stages with recessed grille windows on every face.
    for level in range(5):
        floor = -24 - 56 * level
        for x in (20,60):
            for z in (-50,-10):
                for dy in (24,48):
                    add('3062b',x,floor-dy,z)
        add('3005',40,floor-24,-30)
        holder = add('4733',40,floor-48,-30,'black')
        # Recessed windows mount directly to the central SNOT brick.
        rotations = [
            ((0,0,1, 1,0,0, 0,1,0), 2),
            ((0,-1,0, 1,0,0, 0,0,1), 4),
            ((0,0,-1, 1,0,0, 0,-1,0), 3),
            ((0,1,0, 1,0,0, 0,0,-1), 1),
        ]
        for rot, connector in rotations:
            model.attach('2412b', color='tan', to=holder.open[connector],
                         by=('hole', 0), orient=Pose(rot))
        tower_floor(floor-56, level%2==0)

    # Lower wing: two storeys of paired piers and continuous cornices.
    piers=[(-60,30),(-60,70),(-20,30),(-20,70)]
    for x,z in piers:
        for level in range(2):
            for dy in (24,48):
                add('3062b',x,-24-level*56-dy,z)
    for floor in (-24,-80):
        for dy in (24,48):
            add('3622',40,floor-dy,30,turn=90)
        for x in (-40,0):
            add('3004',x-10,floor-24,50)
            holder = add('4733',x,floor-48,50,'black')
            for rot, connector in [((0,0,1,1,0,0,0,1,0),2),
                                   ((0,0,-1,1,0,0,0,-1,0),3)]:
                model.attach('2412b', color='tan', to=holder.open[connector],
                             by=('hole', 0), orient=Pose(rot))
    for y in (-80,-136):
        for x in (-50,-10,30):
            add('3021',x,y,50,turn=90)
    for x in (-50,-10,30):
        add('3044b',x,-160,50,'dark bluish grey',90)
    add('3023b',50,-136,10)
    add('3044b',50,-160,10,'dark bluish grey',90)
    add('59900',-60,-160,30)

    # The four-sided clock chamber.
    for x in (20,60):
        for z in (-50,-10):
            add('3005',x,-328,z)
    for x,z,turn in [(40,-50,0),(60,-30,90),(40,-10,180),(20,-30,270)]:
        add('87087',x,-328,z,'white',turn)
    faces=[
        ((0,0,1,1,0,0,0,1,0),(40,-318,-68),(1,0,0,0,0,-1,0,1,0),(40,-318,-76)),
        ((0,-1,0,1,0,0,0,0,1),(78,-318,-30),(0,-1,0,0,0,-1,1,0,0),(86,-318,-30)),
        ((0,0,-1,1,0,0,0,-1,0),(40,-318,8),(-1,0,0,0,0,-1,0,-1,0),(40,-318,16)),
        ((0,1,0,1,0,0,0,0,-1),(2,-318,-30),(0,1,0,0,0,-1,-1,0,0),(-6,-318,-30)),
    ]
    for rot,t,face_rot,face_t in faces:
        model.add('3022',color='tan',pose=Pose(rot,t))
        model.add('4150p03',color='white',pose=Pose(face_rot,face_t))
    tower_floor(-336)

    # Dark cornice and the original tapered spire.
    add('3623',40,-344,-30,'dark bluish grey',90)
    for x in (20,60):
        for z in (-50,-10):
            add('6141',x,-344,z,'dark bluish grey')
    seat = add('3024',40,-352,-30,'black')
    crown = model.attach('3022', color='tan', to=seat.stud[0],
                         by=('tube', 0), orient=ID)
    roof = model.attach('3688', color='dark bluish grey', to=crown.stud[0],
                        by=('hole', 0), orient=ID)
    model.attach('59900', color='dark bluish grey', to=roof.open[0],
                 by=('tube', 0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
