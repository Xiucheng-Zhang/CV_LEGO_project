"""A reduced-piece Big Ben, using only the supplied set's inventory."""
from brickagent import Assembly, Pose, parts, check

I=(1,0,0,0,1,0,0,0,1)
R=(0,0,1,0,1,0,-1,0,0)
FRONT=(0,0,1,1,0,0,0,1,0)
RIGHT=(0,-1,0,1,0,0,0,0,1)
BACK=(0,0,-1,1,0,0,0,-1,0)
LEFT=(0,1,0,1,0,0,0,0,-1)

def build():
    model=Assembly('Big Ben — reduced edition')
    def put(p,x,y,z,c=19,r=I):
        return model.add(p, color=c, pose=Pose(r,(x,y,z)))
    # The two original base plates and their printed display border.
    for x in (-60,60): put('3033',x,-8,0,0,R)
    for x in (-100,100):
        for z in (-90,90): put('3069b',x,-16,z,0)
    for x in (-110,110): put('4162',x,-16,0,0,R)
    put('4162',0,-16,90,0)
    put('4162p0g',0,-16,-90,0)
    put('4162',0,-16,-70,71)
    for x in (-90,90): put('4162',x,-16,0,71,R)
    for x in (-60,-20): put('3021',x,-16,-30,288,R)
    # Architecture is shifted half a stud onto the base's native stud grid.
    def a(p,x,y,z,c=19,r=I): return put(p,x-10,y,z,c,r)
    def t(p,x,y,z,c=19,r=I): return a(p,x,y,z+20,c,r)
    def tower_band(y):
        t('3021',40,y,-20)
        t('3623',40,y,-50)
    # Five two-brick storeys; recessed grilles attach directly to the core.
    for level in range(5):
        y=-16-56*level
        tower_band(y)
        for x in (20,60):
            for z in (-50,-10):
                for h in (24,48): t('3005' if level<2 else '3062b',x,y-h,z)
        t('3005',40,y-24,-30)
        t('4733',40,y-48,-30,0)
        for x,z,r in ((40,-48,FRONT),(58,-30,RIGHT),(40,-12,BACK),(22,-30,LEFT)):
            t('2412b',x,y-28,z,19,r)
    tower_band(-296)
    # Four clock faces on the original white side-stud mounts.
    for x in (20,60):
        for z in (-50,-10): t('3005',x,-320,z)
    for x,z,r in ((40,-50,I),(60,-30,(0,0,-1,0,1,0,1,0,0)),(40,-10,(-1,0,0,0,1,0,0,0,-1)),(20,-30,R)):
        t('87087',x,-320,z,15,r)
    for x,z,r,clockr in (
        (40,-68,FRONT,(1,0,0,0,0,-1,0,1,0)),
        (78,-30,RIGHT,(0,-1,0,0,0,-1,1,0,0)),
        (40,8,BACK,(-1,0,0,0,0,-1,0,-1,0)),
        (2,-30,LEFT,(0,1,0,0,0,-1,-1,0,0))):
        t('3022',x,-310,z,19,r)
        dx,dz=(x-40)/38,(z+30)/38
        t('4150p03',x+8*dx,-310,z+8*dz,15,clockr)
    tower_band(-328)
    for x in (20,60):
        for z in (-50,-10): t('6141',x,-336,z,72)
    t('3623',40,-336,-30,72,R)
    t('3024',40,-344,-30,0)
    t('3022',40,-352,-30)
    for z in (-40,-20): t('3023b',40,-360,z)
    t('3688',40,-408,-30,72)
    t('59900',40,-432,-30,72)
    # Two-storey lower wing, with repeated stone columns and pitched roof.
    def wing_band(y):
        for x in (-30,10): a('3021',x,y,50,19,R)
        a('3623',40,y,50,19,R)
    for level in range(2):
        y=-16-56*level
        wing_band(y)
        for x in (-40,0,40):
            for z in (30,70):
                for h in (24,48): a('3062b',x,y-h,z)
        for h in (24,48):
            a('3004',-30,y-h,50)
            a('3622',20,y-h,50)
    wing_band(-128)
    for x in (-30,10): a('3044b',x,-152,50,72,R)
    for x in (-40,40):
        for z in (30,70): a('59900',x,-152,z)
    return model

if __name__ == '__main__':
    m=build()
    print('Pieces:',len(parts(m)))
    check(m)
    m.write('model.mpd')
