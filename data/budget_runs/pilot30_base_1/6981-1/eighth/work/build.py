from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Aerial Intruder — compact')
    base = m.add('3036', color='black')
    spine = m.add('3029', pose=move(0,-8,-160) @ spin(UP,90), color='black')
    # Broad swept wings carry the two double-bubble pods.
    for side in (-1,1):
        wing = m.add('3933' if side < 0 else '3934',
                     pose=move(side*140,-8,-40) @ spin(UP,side*90), color='black')
        block = m.add('2434', pose=move(side*180,-56,-40) @ spin(UP,-90), color='black')
        for face in (-1,1):
            hrot = Pose((0,-face,0, -face,0,0, 0,0,-1))
            hinge = m.add('3937', pose=move(side*180+face*44,-36,-70) @ hrot, color='black')
            crot = Pose((0,-face,0, face,0,0, 0,0,1))
            m.attach('2418a', to=hinge.hinge[0], by=('hinge',0), orient=crot, color='trans neon green')
    rear = m.add('2443', pose=move(0,-72,50) @ spin(UP,180), color='black')
    m.attach('2418a', to=rear.hinge[4], by=('hinge',0),
             orient=Pose((-1,0,0, 0,0,-1, 0,-1,0)), color='trans neon green')
    anchor=m.attach('4275b',to=rear.open[1],by=('hole',0),orient=spin(UP,-90),color='black')
    tilt=spin((1,0,0),-45)
    upper=m.attach('4276b',to=anchor.hinge[0],by=('hinge',0),orient=tilt @ spin(UP,90),color='white')
    canopy=m.attach('2408p01',to=upper.open[0],by=('hole',7),orient=tilt,color='trans neon green')
    radarfoot=m.attach('4032a',to=canopy.stud[7],by=('hole',0),orient=tilt,color='white')
    radarhinge=m.attach('4276b',to=radarfoot.stud[0],by=('hole',0),orient=tilt @ spin(UP,-90),color='white')
    radar_tilt=spin((1,0,0),-10)
    radarlevel=m.attach('4275b',to=radarhinge.hinge[0],by=('hinge',0),orient=radar_tilt @ spin(UP,90),color='black')
    m.attach('4285a',to=radarlevel.open[0],by=('hole',0),orient=radar_tilt,color='black')
    for side in (-1,1):
        # Long outrigger with a finned white rear thruster.
        support=m.add('4476',pose=move(side*320,-36,20) @ Pose((0,-side,0,side,0,0,0,0,1)),color='black')
        bracket=m.add('3956',pose=move(side*300,-36,40) @ Pose((0,0,-side,-side,0,0,0,1,0)),color='black')
        m.add('4591',pose=move(side*300,-36,48) @ Pose((0,0,-side,-side,0,0,0,1,0)),color='white')
    return m

if __name__ == '__main__':
    from brickagent import check
    check(build())
