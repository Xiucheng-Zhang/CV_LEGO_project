"""A 52-piece repair truck retaining the cab, cupboards and basket lift."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    m = Assembly('reduced repair truck')
    def add(p, c, x, y, z, rot=ID):
        return m.add(p, color=c, pose=move(x,y,z) @ rot)
    q = spin(UP, 90)
    opposite = spin(UP, 180)
    # Full-length connected chassis, wheel mountings, and wheels.
    add('2445','dark bluish grey',0,0,0,q)
    for z in (-80,80):
        for side in (-1,1):
            mount = add('4488','black',side*20,-8,z, ID if side==1 else opposite)
            rim = m.attach('6014a',to=mount.hinge[0],by=('hinge',0),
                           orient=q if side==1 else spin(UP,-90),color='light bluish grey')
            m.attach('6015',to=rim.fixed[0],by=('fixed',0),orient=q if side==1 else spin(UP,-90),color='rubber black')
    add('3029','light bluish grey',0,-16,0,q)
    for z in (-80,80):
        for side in (-1,1):
            add('50745','dark bluish grey',side*40,-40,z,q if side==1 else spin(UP,-90))
    # Rear deck supported at its front as well as by the rear arches.
    for x in (-30,30):
        add('2877','dark bluish grey',x,-40,20,q)
    add('3033','dark bluish grey',0,-48,60,q)
    # Broad yellow front and cab.
    front = add('30414','black',0,-40,-110)
    m.attach('3020',to=front.open[0],by=('hole',1),
             orient=Pose((1,0,0,0,0,-1,0,1,0)),color='light bluish grey')
    add('3795','yellow',0,-48,-100)
    for x in (-40,0,40):
        add('3039','yellow',x,-72,-110)
    add('3821','yellow',-50,-72,-90)
    add('3822','yellow',50,-72,-90)
    for x in (-50,50):
        add('3004','yellow',x,-72,-20,q)
        add('3245a','yellow',x,-120,-20,q)
    add('3010','yellow',0,-72,-30)
    add('4176','trans brown',0,-120,-90)
    add('52031','yellow',0,-136,-30)
    add('3666','yellow',0,-128,-10)
    add('3666','white',0,-136,-10)
    for x in (-40,40):
        add('3069b','trans orange',x,-144,-10)
    # Two outward-facing service cupboards.
    for z in (70,130):
        cupboard = add('4532','light bluish grey',-40,-96,z,spin(UP,-90))
        add('4533','white',-57,-92,z+24,opposite)
    for x in (-50,-30):
        add('6636','yellow',x,-104,100,spin(UP,-90))
    # The pin is seated in a single mounting plate on a brick pedestal.
    add('3003','yellow',20,-72,0)
    plate = add('3176','yellow',20,-80,0,opposite)
    pivot_rot = Pose((-1,0,0,0,0,1,0,1,0))
    pivot = m.attach('41532',to=plate.socket[0],by=('pin',0),orient=pivot_rot,color='black')
    arm = m.attach('30388',to=pivot.hinge[0],by=('hinge',1),orient=q,color='light bluish grey')
    end_rot = Pose((0,0,-1,1,0,0,0,-1,0))
    end = m.attach('30386',to=arm.hinge[0],by=('hinge',1),orient=end_rot,color='light bluish grey')
    m.attach('51858',to=end.hinge[0],by=('hinge',0),orient=opposite,color='white')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
