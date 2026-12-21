"""A lighter Galactic Peace Keeper with a rigid hull and compact prison pod."""
from brickagent import Assembly, Pose, ID, UP, spin, move


def build():
    model = Assembly('Galactic Peace Keeper — reduced')
    def add(part, color, xyz, rot=ID):
        return model.add(part, color=color, pose=move(*xyz) @ rot)
    ry = spin(UP, 90)
    rear = Pose(rot=(1,0,0, 0,0,-1, 0,1,0))
    front = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    # The long keel and two cross members carry the entire craft.
    add('3034',1,(0,0,-2),ry)
    add('4854',1,(0,-24,-22),ry)
    add('4854',1,(0,-24,78),ry)
    add('3747a',1,(0,-24,-72))
    for z in [-72,88]: add('3460',0,(0,-32,z))
    for x in [-30,30]: add('3666',0,(x,-32,-2),ry)
    # Keep the tapered nose and the red canopy at their original size.
    add('4856',0,(0,-48,-132),spin(UP,180))
    add('2450',0,(50,-56,-132))
    add('2450',0,(-50,-56,-132),spin(UP,-90))
    add('4859',0,(0,-56,-202))
    add('3039p23',1,(0,-56,-92),spin(UP,180))
    # Rear-supported police fairings replace several forward brackets.
    for x,part,orient in [(-60,'2468p53',front),(60,'2468p54',Pose(rot=(0,0,-1,-1,0,0,0,1,0)))]:
        add('3794a',0,(x,-40,88))
        support=add('4070',1,(x,-64,88))
        panel=add(part,0,(x,-54,-54),orient)
        model.attach('6141',to=panel.open[0],by=('tube',0),color=36)
    # A compact, solid canopy pedestal.
    add('3020',0,(0,-40,38))
    add('3001',0,(0,-64,18))
    add('3004',1,(-10,-88,18),ry)
    add('3020',0,(0,-96,18))
    add('3710',1,(0,-104,8))
    roof=add('4315',1,(0,-112,8))
    model.attach('2507',to=roof.hinge[0],by=('hinge',0),orient=ID,color=36)
    # A longitudinal plate ties the compact rear compartment to the cockpit.
    add('3710',0,(10,-48,78),ry)
    for y in [-56,-64]: add('3024',0,(10,y,108))
    add('3023b',1,(10,-72,98),ry)
    add('4070',1,(10,-96,88))
    add('4070',1,(10,-86,58),rear)
    # Rear compartment, shortened by removing stacked trim plates.
    dz=-12
    dy=-8
    add('4857',1,(0,-88+dy,54+dz),front)
    add('3023b',1,(0,-86,50),rear)
    for x in [-30,30]:
        add('3023b',1,(x,-96,50),Pose(rot=(0,0,1,1,0,0,0,1,0)))
    for x,part,orient in [(-30,'2362ap53',Pose(rot=(0,0,-1,-1,0,0,0,1,0))), (30,'2362ap54',Pose(rot=(0,0,1,1,0,0,0,1,0)))]:
        add(part,0,(x,-88+dy,70+dz),orient)
        add('3004',1,(x,-88+dy,142+dz),Pose(rot=(0,0,-1,-1,0,0,0,1,0)))
        add('4590',0,(x,-88+dy,174+dz),Pose(rot=(0,0,1 if x<0 else -1,1 if x<0 else -1,0,0,0,1,0)))
    back=add('4854',1,(0,-88+dy,150+dz),rear)
    window=add('4033',1,(0,-126,66),rear)
    model.attach('3855b',to=window.hinge[0],by=('hinge',0),color=36)
    # Simple rigid outriggers retain the paired blue weapon pods.
    for side in [-1,1]:
        add('3666',0,(side*80,-24,28))
        orient=spin(UP,90 if side<0 else 180)
        wing=add('2450',1,(side*130,-32,48),orient)
        gun=model.attach('4733',to=wing.stud.near((side*130,-32,28)),by=('hole',0),orient=ID,color=0)
        model.attach('4589',to=gun.open[2],by=('tube',0),color=36)
        model.attach('6141',to=wing.stud.near((side*150,-32,68)),by=('tube',0),color=36)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
