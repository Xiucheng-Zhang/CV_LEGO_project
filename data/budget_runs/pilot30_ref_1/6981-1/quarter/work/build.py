"""A compact 58-piece Blacktron Aerial Intruder."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    m = Assembly('Aerial Intruder reduced')
    def add(p,x,y,z,c='black',r=ID):
        return m.add(p, color=c, pose=move(x,y,z) @ r)
    ry = Pose((0,0,1, 0,1,0, -1,0,0))
    rear = spin(UP,180)
    add('3036',0,0,0)
    for s in [-1,1]:
        add('2465',s*70,-24,-100,r=ry)
        add('3933' if s<0 else '3934',s*140,-32,-40,r=ry if s<0 else spin(UP,90))
        body=add('2434',s*200,-80,-80,r=ry)
        add('2434',s*200,-80,0,r=ry)
        add('3020',s*200,-88,-40,r=ry)
        for side in [-1,1]:
            rot=Pose((0,-side,0, side,0,0, 0,0,1))
            h=add('3937',s*200+side*44,-60,-110,r=Pose((0,-side,0,-side,0,0,0,0,-1)))
            m.attach('2418a',to=h.hinge[0],by=('hinge',0),orient=rot,color='trans neon green')
        # Outrigger and white engine.
        st=add('4476',s*340,-60,40,r=Pose((0,-s,0,s,0,0,0,0,1)))
        br=add('3956',s*320,-60,60,r=Pose((0,0,-s,-s,0,0,0,1,0)))
        add('4591',s*320,-60,68,'white',Pose((0,0,-s,-s,0,0,0,1,0)))
        # The thin green roof closes the gap between each pair of bubbles.
        hb=add('4275b',s*200-10,-96,-60,r=ry)
        pr=Pose((-1,0,0,0,-0.7071067811865476,0.7071067811865476,0,0.7071067811865476,0.7071067811865476))
        hl=m.attach('4276b',to=hb.hinge[0],by=('hinge',0),orient=pr @ spin(UP,90),color='black')
        m.attach('2466',to=hl.open[0],by=('hole',3),orient=pr,color='trans neon green')
    # Main spine and rear octagonal window.
    for side in [-1,1]:
        add('3020',side*40,-40,-60)
    add('3029',0,-48,-140,r=ry)
    frame=add('2443',0,-72,50,r=rear)
    m.attach('2418a',to=frame.hinge[4],by=('hinge',0),orient=Pose((-1,0,0,0,0,-1,0,-1,0)),color='trans neon green')
    hinge=add('4275b',-10,-80,40,r=ry)
    tilt=spin((1,0,0),-45)
    leaf=m.attach('4276b',to=hinge.hinge[0],by=('hinge',0),orient=tilt @ spin(UP,90),color='black')
    panel=m.attach('2408p01',to=leaf.open[0],by=('hole',8),orient=tilt,color='trans neon green')
    # Level turret on the sloping canopy.
    riser=m.attach('3004',to=panel.stud[7],by=('hole',0),orient=tilt @ ry,color='white')
    tb=m.attach('4275b',to=riser.stud[0],by=('hole',0),orient=tilt @ ry,color='white')
    tl=m.attach('4276b',to=tb.hinge[0],by=('hinge',0),orient=spin(UP,90),color='white')
    dish=m.attach('4285a',to=tl.open[0],by=('hole',0),orient=ID,color='black')
    cap=m.attach('3022',to=dish.stud[0],by=('hole',0),orient=ID,color='black')
    for idx,rot,hole in [(0,ry,1),(2,spin(UP,90),0)]:
        arm=m.attach('4596',to=cap.stud[idx],by=('hole',hole),orient=rot,color='white')
        m.attach('6141',to=arm.tube[0],by=('stud',0),color='trans neon green')
    for s in [-1,1]:
        add('4229',s*60,8,20,'white',rear)
        add('3795',s*60,0,-200,'white',ry)
        add('4229',s*60,8,-220,'white',rear)
        # Forward sensor whips.
        cl=add('4081b',s*70,-32,-230,r=ry if s<0 else spin(UP,90))
        m.attach('2569',to=cl.clip[0],by=('bar',0),orient=spin((1,0,0),90),color='trans neon green')
    return m

if __name__ == '__main__':
    from brickagent import check
    check(build())
