"""A compact six-wheel logging truck, with a working articulated crane."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    m = Assembly('compact logging truck')
    # The two long chassis beams carry all three axles.
    rails = [m.add('2465', color='black', pose=move(x,-24,0) @ spin(UP,90)) for x in (-10,10)]
    for z in (-120,40,120):
        for x,rot in ((-20,180),(20,0)):
            mount = m.add('4488',color='black',pose=move(x,0,z) @ spin(UP,rot))
            rim = m.attach('6014a',to=mount.hinge[0],by=('hinge',0),color='light bluish grey')
            m.attach('87697',to=rim.fixed[0],by=('fixed',0),color='rubber black')
    # Six-stud-wide cab: doors and full-height side panels support the glazing and roof.
    deck = m.add('3032', color='green',pose=move(0,-32,-120))
    for x,s in ((-50,'3821'),(50,'3822')):
        m.attach(s,to=deck.stud.near((x,-32,-150)),by=('hole',0),orient=ID,color='green')
    m.add('4176',color='trans clear',pose=move(0,-104,-150))
    for x,r in ((-50,90),(50,-90)):
        m.add('87544',color='green',pose=move(x,-104,-80) @ spin(UP,r))
    m.add('52031',color='green',pose=move(0,-120,-90))
    # Two wide bolsters carry the four tall log-retaining posts.
    for z in (-50,70):
        bolster=m.add('3666',color='green',pose=move(0,-32,z))
        for x,r in ((-50,90),(50,-90)):
            m.attach('87617',to=bolster.stud.near((x,-32,z)),by=('tube',0),orient=spin(UP,r),color='black')
    base=m.add('3020',color='dark bluish grey',pose=move(0,-32,140))
    lower=m.attach('3941',to=base.stud.near((-10,-32,130)),by=('hole',0),orient=ID,color='yellow')
    upper=m.attach('3941',to=lower.stud[0],by=('hole',0),orient=ID,color='yellow')
    axle=m.attach('32062',to=upper.cross[0],by=('axle',0),orient=spin((0,0,1),90),slide=16,color='red')
    pivot=m.attach('30552',to=axle.axle[0],by=('cross',0),orient=Pose(rot=(-1,0,0,0,0,1,0,1,0)),slide=14,color='black')
    # The 60-degree main boom and 20-degree jib keep the claw clear of the cab.
    boomrot=Pose(rot=(0,0,1,-0.8660254037844386,0.5,0,-0.5,-0.8660254037844386,0))
    boom=m.attach('30387',to=pivot.hinge[0],by=('hinge',1),orient=boomrot,color='yellow')
    end=m.attach('30387',to=boom.hinge[0],by=('hinge',1),orient=spin((1,0,0),-20) @ spin(UP,-90),color='yellow')
    wristrot=spin((1,0,0),-20) @ Pose(rot=(-1,0,0,0,0,1,0,1,0))
    wrist=m.attach('30396',to=end.hinge[0],by=('hinge',0),orient=wristrot,color='yellow')
    body=m.attach('3022',to=wrist.open[0],by=('hole',1),orient=wristrot @ spin(UP,180),color='light bluish grey')
    bar=m.attach('48336',to=body.stud[0],by=('hole',0),orient=wristrot @ spin(UP,180),color='black')
    for offset,rot in ((-10,spin((1,0,0),31)),(10,spin(UP,180) @ spin((1,0,0),90))):
        m.attach('92220',to=bar.bar[0],by=('clip',0),orient=rot,slide=offset,color='yellow')
    m.attach('4079',to=base.stud.near((30,-32,130)),by=('hole',0),orient=ID,color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
