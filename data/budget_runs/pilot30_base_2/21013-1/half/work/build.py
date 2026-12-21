"""A reduced-piece Elizabeth Tower and Westminster wing."""
from brickagent import Assembly, Pose, ID, move, spin, UP


def build():
    m = Assembly('Big Ben — reduced edition')
    turn = spin(UP, 90)
    def put(part, x, y, z, c='tan', rot=ID):
        return m.add(part, pose=move(x,y,z) @ rot, color=c)
    def tower_floor(y):
        put('3623',40,y,-50)
        put('3021',40,y,-20)
    def wing_floor(y, alternate=False):
        if not alternate:
            put('3021',-40,y,20)
            put('3623',-40,y,50)
            put('3021',10,y,30,rot=turn)
        else:
            put('3021',0,y,20)
            put('3623',0,y,50)
            put('3021',-50,y,30,rot=turn)
    window_rots = {1:(0,1,0,1,0,0,0,0,-1),2:(0,0,1,1,0,0,0,1,0),3:(0,0,-1,1,0,0,0,-1,0),4:(0,-1,0,1,0,0,0,0,1)}
    def windows(hub):
        for i,r in window_rots.items():
            m.attach('2412b',to=hub.open[i],by=('hole',0),orient=Pose(r),color='tan')
    # Original presentation base and label.
    for x in (-60,60): put('3033',x,-8,0,'black',turn)
    for x in (-100,100):
        for z in (-90,90): put('3069b',x,-16,z,'black')
    for x in (-110,110): put('4162',x,-16,0,'black',turn)
    put('4162',0,-16,90,'black')
    put('4162p0g',0,-16,-90,'black')
    put('4162',0,-16,-70,'light bluish grey')
    for x in (-90,90): put('4162',x,-16,0,'light bluish grey',turn)
    for x in (-60,-20): put('3021',x,-16,-30,'dark green',turn)
    for x in (-40,40): put('2431',x,-16,70,'light bluish grey')
    # Jumper foundations retain the half-stud offset of the architecture.
    for x,z in [(-60,10),(-60,50),(0,30),(20,50),(60,-10),(20,-50),(60,-50)]:
        put('3794b',x,-16,z,'light bluish grey')
    # Lower storeys use the same recessed windows as the upper tower.
    for level in range(2):
        y=-24-56*level
        tower_floor(y)
        wing_floor(y, bool(level%2))
        for top in (y-24,y-48):
            for x,z in [(60,-50),(60,-10),(20,-50)]: put('3005',x,top,z)
            if top == y-24:
                put('3005',40,top,-30)
            else:
                windows(put('4733',40,top,-30,'black'))
            put('3004',20,top,0,rot=turn)
            for x,z in [(-60,10),(-60,50),(20,50)]: put('3062b',x,top,z)
        put('3005',-20,y-24,30)
        hub=put('4733',-20,y-48,30,'black')
        for i in (2,3):
            # Vertical recessed windows, attached directly without backing plates.
            rot = Pose((0,0,1, 1,0,0, 0,1,0)) if i==2 else Pose((0,0,-1, 1,0,0, 0,-1,0))
            m.attach('2412b',to=hub.open[i],by=('hole',0),orient=rot,color='tan')
    wing_floor(-136)
    for x in (-40,0): put('3044b',x,-160,20,'dark bluish grey')
    for x,z in [(-60,10),(-60,50),(20,50),(20,10)]: put('59900',x,-160,z)
    # Three full-height upper stages retain the four fluted corner piers.
    for level in range(3):
        y=-136-56*level
        tower_floor(y)
        for top in (y-24,y-48):
            for x in (20,60):
                for z in (-50,-10): put('3062b',x,top,z)
        put('3005',40,y-24,-30)
        hub=put('4733',40,y-48,-30,'black')
        windows(hub)
    # Four printed clocks, retaining the original square tan surrounds.
    tower_floor(-304)
    for x in (20,60):
        for z in (-50,-10): put('3005',x,-328,z)
    clock_parts = [
        ('87087',15,40,-328,-50,(1,0,0,0,1,0,0,0,1)),
        ('87087',15,60,-328,-30,(0,0,-1,0,1,0,1,0,0)),
        ('87087',15,40,-328,-10,(-1,0,0,0,1,0,0,0,-1)),
        ('87087',15,20,-328,-30,(0,0,1,0,1,0,-1,0,0)),
        ('3022',19,40,-318,-68,(0,0,1,1,0,0,0,1,0)),
        ('4150p03',15,40,-318,-76,(1,0,0,0,0,-1,0,1,0)),
        ('3022',19,78,-318,-30,(0,-1,0,1,0,0,0,0,1)),
        ('4150p03',15,86,-318,-30,(0,-1,0,0,0,-1,1,0,0)),
        ('3022',19,40,-318,8,(0,0,-1,1,0,0,0,-1,0)),
        ('4150p03',15,40,-318,16,(-1,0,0,0,0,-1,0,-1,0)),
        ('3022',19,2,-318,-30,(0,1,0,1,0,0,0,0,-1)),
        ('4150p03',15,-6,-318,-30,(0,1,0,0,0,-1,-1,0,0)),
    ]
    for p,c,x,y,z,r in clock_parts: put(p,x,y,z,c,Pose(r))
    tower_floor(-336)
    # Compact dark cornice, tan lantern and the original pointed spire.
    put('3623',40,-344,-30,'dark bluish grey',turn)
    for x in (20,60):
        for z in (-50,-10): put('6141',x,-344,z,'dark bluish grey')
    put('3024',40,-352,-30,'black')
    put('3022',40,-360,-30)
    for x in (30,50):
        for z in (-40,-20): put('6141',x,-368,z)
    put('3688',40,-416,-30,'dark bluish grey')
    put('59900',40,-440,-30,'dark bluish grey')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
