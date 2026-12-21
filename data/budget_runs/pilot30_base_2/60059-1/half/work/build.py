"""A compact six-wheel logging truck, using the original inventory."""
from brickagent import Assembly, Pose, ID, UP, move, spin, check, parts, connections


def build():
    m = Assembly('reduced_logging_truck')
    def add(p, c, x=0, y=0, z=0, r=ID):
        return m.add(p, color=c, pose=move(x,y,z) @ r)
    rz = spin(UP,90)
    # Two long sills bind all three axles into one chassis.
    for z in (-160,40):
        add('3832',72,y=8,z=z,r=rz)
    for x in (-10,10):
        add('2465',0,x,-24,-80,rz)
    for z in (-200,0,80):
        for side in (-1,1):
            mount=add('4488',0,20*side,0,z,ID if side==1 else spin(UP,180))
            wheel=m.attach('6014a',to=mount.hinge[0],by=('hinge',0),color=71)
            m.attach('87697',to=wheel.fixed[0],by=('fixed',0),color=256)
            add('50745',0,40*side,-24,z,spin(UP,90*side))
    # Cab floor, yellow waistline, doors and glass.
    nose=add('87609',2,0,-40,-250)
    for x in (-30,30):
        add('3021',2,x,-32,-180)
    for x in (-50,50):
        add('3710',14,x,-40,-220,rz)
    add('3666',14,0,-40,-170)
    for x in (-20,20):
        add('87544',2,x,-112,-170)
    for x in (-50,50):
        add('87544',2,x,-112,-180,spin(UP,-90 if x>0 else 90))
    add('3822',2,50,-64,-250)
    add('3821',2,-50,-64,-250)
    add('4176',47,0,-112,-250)
    for x in (-20,20):
        add('32028',0,x,-120,-250)
    roof=add('52031',2,0,-136,-190)
    add('3666',2,0,-120,-170)
    clips=[]
    for x in (-30,30):
        clips.append(add('2555',72,x,-144,-190,rz))
    import math
    angle=math.radians(14)
    rackrot=Pose((0,1,0,math.sin(angle),0,-math.cos(angle),-math.cos(angle),0,-math.sin(angle)))
    m.attach('92589',to=clips[0].clip[0],by=('bar',2),orient=rackrot,slide=10.5,color=148)
    for x in (-50,50):
        add('6141',57,x,-128,-170)
    # A deeper green front, with a two-row grille and full-width bumper.
    face_rot=Pose((-1,0,0,0,0,1,0,1,0))
    m.attach('87609',to=nose.open[0],by=('hole',9),orient=face_rot,color=2)
    plate_rot=Pose((0,0,1,1,0,0,0,1,0))
    for x in (-20,20):
        add('3021',2,x,-14,-276,plate_rot)
    for y in (-34,-14):
        add('2412b',0,0,y,-284,face_rot)
    add('6636',0,0,6,-284,face_rot)
    for x in (-30,30):
        add('54200',47,x,-34,-276,plate_rot)
    # Flat load deck and four tall stakes.
    add('3032',2,0,-32,-60,rz)
    for z in (-140,20):
        add('3795',71,0,-32,z)
        for x in (-30,30):
            clip=add('92280',71,x,-40,z,spin(UP,-90 if x>0 else 90))
            m.attach('87617',to=clip.clip[0],by=('bar',0),orient=spin(UP,-90 if x>0 else 90),color=0)
    add('3666',2,0,-32,50)
    # Rear crane pedestal and operator's platform.
    base=add('32001',0,0,-32,120,rz)
    pillar=m.attach('3941',to=base.stud.near((-10,-32,140)),by=('hole',0),orient=ID,color=14)
    pillar=m.attach('3941',to=pillar.stud[0],by=('hole',0),orient=ID,color=14)
    cap=m.attach('6232',to=pillar.stud[0],by=('hole',0),orient=ID,color=14)
    platform=m.attach('11212',to=cap.stud[0],by=('hole',3),orient=ID,color=72)
    # The hinge drive stands at the right edge, with the seat alongside it.
    lift=m.attach('3623',to=platform.stud[6],by=('hole',0),orient=rz,color=1)
    support=m.attach('2458',to=lift.stud[0],by=('hole',0),orient=spin(UP,90),color=72)
    block=m.attach('63869',to=support.pin[0],by=('socket',0),orient=Pose((0,0,-1,1,0,0,0,-1,0)),color=71)
    axle=m.attach('32062',to=block.cross[0],by=('axle',0),slide=10,color=4)
    hinge=m.attach('30552',to=axle.axle[0],by=('cross',0),orient=Pose((-1,0,0,0,0,1,0,1,0)),slide=10,color=0)
    m.attach('4079',to=platform.stud[1],by=('hole',0),orient=ID,color=1)
    # Raised elbow and a forward horizontal reach.
    armrot=Pose((0,0,1,-2**-.5,2**-.5,0,-2**-.5,-2**-.5,0))
    arm=m.attach('30387',to=hinge.hinge[0],by=('hinge',1),orient=armrot,color=14)
    fore=m.attach('30387',to=arm.hinge[0],by=('hinge',1),orient=spin(UP,-90),color=14)
    wrist=m.attach('30396',to=fore.hinge[0],by=('hinge',0),orient=Pose((-1,0,0,0,0,1,0,1,0)),color=14)
    # A compact suspended grapple, with opposed yellow fingers.
    pin=m.attach('6628',to=wrist.ball[0],by=('ball',0),orient=Pose((0,1,0,1,0,0,0,0,-1)),color=0)
    griprot=Pose((0,1,0,0,0,-1,-1,0,0))
    grip=m.attach('3700',to=pin.pin[0],by=('socket',0),orient=griprot,color=14)
    jawclip=m.attach('4085c',to=grip.open[0],by=('hole',0),orient=griprot,color=0)
    bar=m.attach('30374',to=jawclip.clip[0],by=('bar',0),orient=spin((0,0,1),90),slide=16,color=14)
    for offset in (-26,-6,30):
        m.attach('92220',to=bar.bar[0],by=('clip',0),orient=spin((1,0,0),31) if offset==-6 else spin((1,0,0),-31) @ spin(UP,180),slide=offset,color=14)
    return m


if __name__ == '__main__':
    model=build()
    print('components',len(connections(model).components),'parts',len(parts(model)))
    check(model)
    model.write('model.mpd')
