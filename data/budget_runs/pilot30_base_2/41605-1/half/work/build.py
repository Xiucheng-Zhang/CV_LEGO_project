"""A hollow-headed, reduced-piece BrickHeadz Thanos."""
from brickagent import Assembly, Pose, ID


def build():
    model = Assembly('Thanos')

    def put(part, color, xyz, rot=None):
        return model.add(part, color=color, pose=Pose(t=xyz, rot=rot or ID.rot))
    # The original printed face and broad, square head are retained.
    front = (1,0,0, 0,0,-1, 0,1,0)
    back = (1,0,0, 0,0,1, 0,-1,0)
    left = (0,1,0, 0,0,-1, -1,0,0)
    right = (0,-1,0, 0,0,1, -1,0,0)
    rz = (0,0,1, 0,1,0, -1,0,0)
    lz = (0,0,-1, 0,1,0, 1,0,0)
    # Two side columns carry a hollow shell; the roof ties the shell together.
    for x, r in [(-30,rz),(30,lz)]:
        for y in [-152,-192]:
            put('22885',71,(x,y,0),r)
    put('22885',71,(0,-192,-30))
    for y in [-192,-152]:
        put('22885',71,(0,y,30),(-1,0,0,0,1,0,0,0,-1))
    for z in [-20,20]:
        put('3020',30,(0,-200,z))
    for x in [-20,20]:
        put('3020',30,(x,-152,-48),(0,0,1,1,0,0,0,1,0))
    put('87079',30,(0,-172,-56),front)
    eyes = put('92593',30,(0,-142,-56),front)
    put('2431pzi',30,(0,-122,-56),front)
    for i in range(2):
        model.attach('98138pz0', to=eyes.stud[i], by=('tube',0), color=0, orient=Pose(rot=front))
    for y in [-172,-132]:
        put('87079',30,(0,y,48),back)
    for x, r in [(-48,left),(48,right)]:
        put('87079',30,(x,-172,0),r)
        put('3020',30,(x,-132,0),r)
        # A single slope forms each raised ear.
        ear_rot = (0,1,0,1,0,0,0,0,-1) if x<0 else (0,-1,0,-1,0,0,0,0,-1)
        put('85984',30,(x,-132,10),ear_rot)

    # The rear collar joins the hollow head to the torso.
    # Keep the decorated chest, solid blue back, and gold belt.
    put('3022',297,(0,-112,20))
    put('3010py0',272,(0,-104,-30))
    put('3010',272,(0,-104,30))
    for x,r in [(-10,rz),(10,lz)]:
        put('11211',4,(x,-104,0),r)
    put('3010',272,(0,-80,30))
    for y in [-80,-72]:
        put('3710',272,(0,y,-30))
    for x in [-30,-10,10,30]:
        put('3024',297,(x,-64,-30))
    put('3020',0,(0,-56,0),rz)
    for x in [-20,20]:
        put('3022',297,(x,-48,0))
        put('3022',272,(x,-40,0))
    put('3958',0,(0,-32,0))
    # Short articulated arms. The gauntlet keeps its printed Infinity Stones.
    for s, r in [(-1, left),(1, right)]:
        adapter_rot=(0,1,0,0,0,1,1,0,0) if s<0 else (0,-1,0,0,0,1,-1,0,0)
        put('99206',15,(s*36,-94,0),adapter_rot)
        hinge_rot=r if s<0 else (0,-1,0,0,0,-1,1,0,0)
        hinge = put('3937',0,(s*60,-94,0),hinge_rot)
        # Same outward/downward hand pose as the reference model.
        c=3**0.5/2
        handrot=(0,c,0.5, 0,-0.5,c, 1,0,0) if s<0 else (0,-c,-0.5, 0,-0.5,c, -1,0,0)
        hand=model.attach('6134',to=hinge.hinge[0],by=('hinge',0),orient=Pose(rot=handrot),color=30)
        if s<0:
            model.attach('85984',to=hand.open[0],by=('hole',0),orient=Pose(rot=handrot),color=30)
        else:
            # The bracket puts the stones on the front-facing edge of the fist.
            plate=model.attach('3022',to=hand.open[0],by=('hole',0),orient=Pose(rot=handrot),color=297)
            gauntletrot=(-0.5,-c,0,c,-0.5,0,0,0,1)
            bracket=model.attach('99780',to=plate.stud[2],by=('hole',0),orient=Pose(rot=gauntletrot),color=0)
            model.attach('3069bpzj',to=bracket.open[0],by=('hole',0),color=297)
            model.attach('3022',to=bracket.stud[0],by=('hole',0),orient=Pose(rot=gauntletrot),color=297)

    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
