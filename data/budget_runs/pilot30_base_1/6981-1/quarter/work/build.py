"""A 58-piece interpretation of the Blacktron Aerial Intruder."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Aerial Intruder — reduced')
    def add(p, x=0, y=0, z=0, rot=ID, color='black'):
        return m.add(p, pose=move(x,y,z) @ rot, color=color)
    ry = lambda a: spin(UP,a)
    rx = lambda a: spin((1,0,0),a)
    rz = lambda a: spin((0,0,1),a)
    # Long central keel, two single-piece rails, and a swept wing deck.
    base = add('3036')
    keel = add('3029',0,8,-100,ry(90))
    add('3460',0,-8,-210)
    add('3020',0,0,-200)
    for s in (-1,1):
        add('2465',70*s,-32,-100,ry(90))
        wing = add('3933' if s<0 else '3934',140*s,-8,-40,ry(90*s))
        add('3460',140*s,-8,50)
        rear = add('3020',200*s,0,20,ry(90))
        block = add('2434',200*s,-64,20,ry(90))
        add('3934' if s<0 else '3933',140*s,-80,40,ry(90*s))
        add('4859',200*s,-72,0,ry(180),color='white')
        # The outer booms and white finned engines retain the original outline.
        boom = add('4476',340*s,-44,60,rz(90*s))
        bracket = add('3956',320*s,-44,80,Pose((0,0,-s,-s,0,0,0,1,0)))
        m.attach('4591',to=bracket.hole[5],by=('stud',0),orient=Pose((0,0,-s,-s,0,0,0,1,0)),color='white')
        # Two large transparent clamshells per pod, carried on side hinges.
        podbase = add('3795',200*s,-16,-60,ry(90),color='white')
        pod = add('2434',200*s,-64,-80,ry(90))
        for side in (-1,1):
            h = add('3937',200*s+44*side,-44,-110,Pose((0,-side,0,-side,0,0,0,0,-1)))
            m.attach('2418a',to=h.hinge[0],by=('hinge',0),orient=rz(90*side),color='trans neon green')
        # The narrow middle windscreen closes the gap between the octagons.
        ph = add('4275b',200*s-10,-80,-100,ry(-90),color='white')
        pane_rot = rx(-44)
        ph2 = m.attach('4276b',to=ph.hinge[0],by=('hinge',0),orient=pane_rot @ ry(90),color='black')
        m.attach('2466',to=ph2.open[0],by=('hole',0),orient=pane_rot,color='trans neon green')
        # White cap and black dorsal fin.
        cap = add('3020',200*s,-72,-80,ry(90))
    # Rear octagonal window and canopy hinge platform.
    add('3022',0,-8,40)
    frame = add('2443',0,-80,50,ry(180))
    m.attach('2418a',to=frame.hinge[4],by=('hinge',0),orient=rx(-90) @ ry(180),color='trans neon green')
    top = add('3666',0,-88,50)
    hinge = add('4275b',-10,-96,40,ry(-90))
    tilt = rx(-45)
    mating = m.attach('4276b',to=hinge.hinge[0],by=('hinge',0),orient=tilt @ ry(90),color='black')
    canopy = m.attach('2408p01',to=mating.open[0],by=('hole',7),orient=tilt,color='trans neon green')
    # Radar platform rides above the logo canopy.
    riser = m.attach('3004',to=canopy.stud[7],by=('hole',0),orient=tilt,color='white')
    h2 = m.attach('4276b',to=riser.stud[0],by=('hole',0),orient=tilt @ ry(-90),color='white')
    h3 = m.attach('4275b',to=h2.hinge[0],by=('hinge',0),orient=ry(90),color='black')
    spacer = m.attach('3022',to=h3.open[0],by=('hole',0),orient=ID,color='black')
    dish = m.attach('4285a',to=spacer.stud[0],by=('hole',0),orient=ID,color='black')
    for side in (-1,1):
        m.attach('4596',to=dish.stud[0 if side<0 else 3],by=('hole',0),orient=ry(90*side),color='white')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
