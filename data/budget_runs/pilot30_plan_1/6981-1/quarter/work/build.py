"""A reduced, single-object Blacktron spacecraft."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Aerial Intruder — reduced')
    def put(part, xyz, color='black', rot=ID):
        return m.add(part, color=color, pose=move(*xyz) @ rot)
    ry = spin(UP, 90)
    base = put('3036', (0,0,0))
    floor = put('3029', (0,-8,-80), rot=ry)
    for s in (-1,1):
        put('2465', (s*70,-32,-100), rot=ry)
        put('3020', (s*200,0,20), rot=ry)
        put('4477', (s*140,-8,30))
        put('3933' if s<0 else '3934', (s*140,-8,-40), rot=spin(UP, s*90))
        block=put('2434', (s*200,-56,-80), rot=ry)
        for side in (-1,1):
            # Side-facing hinge bases and the two halves of each bubble.
            rot=spin((0,0,1), side*90) @ spin(UP,180)
            h=put('3937',(s*200+side*44,-36,-110),rot=rot)
            m.attach('2418a',to=h.hinge[0],by=('hinge',0),orient=spin((0,0,1), side*90),color='trans neon green')
        put('2434',(s*200,-56,20),rot=ry)
        put('3020',(s*200,-64,-40),rot=ry)
        put('3298',(s*200,-88,-30))
        # Outrigger seated on the rearward side studs of the pod block.
        arm=put('4476',(s*340,-36,60),rot=spin((0,0,1),s*90))
        bracket=put('3956',(s*320,-36,80),rot=Pose((0,0,-s,-s,0,0,0,1,0)))
        put('4591',(s*320,-36,88),'white',Pose((0,0,-s,-s,0,0,0,1,0)))
    # A short rear tower supports the sloping central canopy.
    b=put('3001',(0,-32,20))
    b=m.attach('3001',to=b.stud[0],by=('hole',0),orient=ID,color='black')
    fixed=m.attach('4275b',to=b.stud[2],by=('hole',0),orient=spin(UP,-90),color='black')
    tilted=m.attach('4276b',to=fixed.hinge[0],by=('hinge',0),orient=spin((1,0,0),-45) @ spin(UP,90),color='black')
    canopy=m.attach('2408p01',to=tilted.open[0],by=('hole',7),orient=spin((1,0,0),-45),color='trans neon green')
    rear=put('2443',(0,-72,50),rot=spin(UP,180))
    m.attach('2418a',to=rear.hinge[4],by=('hinge',0),orient=spin((1,0,0),-90) @ spin(UP,180),color='trans neon green')
    # Four low engines also form a broad, level landing footprint.
    for s in (-1,1):
        put('4229',(s*200,8,20),'white',spin(UP,180))
        shoe=put('3022',(s*20,0,-180))
        put('4229',(s*20,8,-180),'white',spin(UP,180))
        mount=put('4081b',(s*70,-40,-230),rot=spin(UP,s*90))
        m.attach('2569',to=mount.clip[0],by=('bar',0),orient=spin((1,0,0),90),color='trans neon green')
    riser=m.attach('3004',to=rear.open[0],by=('hole',1),orient=ID,color='black')
    riser=m.attach('3004',to=riser.stud[0],by=('hole',0),orient=ID,color='black')
    dish=m.attach('4285a',to=riser.stud[0],by=('hole',0),orient=ID,color='black')
    top=m.attach('3709b',to=dish.stud[0],by=('hole',2),orient=ID,color='black')
    scanner_arms=[]
    for s in (-1,1):
        arm=m.attach('4596',to=top.stud[0 if s<0 else 6],by=('hole',0 if s<0 else 1),orient=spin(UP,s*90),color='white')
        scanner_arms.append(arm)
        m.attach('6141',to=arm.tube[0],by=('stud',0),color='trans neon green')
    m.attach('4083',to=scanner_arms[0].stud[0],by=('tube',0),orient=ID,color='black')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
