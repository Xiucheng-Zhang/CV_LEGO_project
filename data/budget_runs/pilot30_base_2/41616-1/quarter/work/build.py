"""A compact Hermione BrickHeadz, using the original printed elements."""
from brickagent import Assembly, Pose, move, spin, UP, ID


def build():
    m = Assembly('Hermione compact')
    def put(part, col, xyz, rot=ID):
        return m.add(part, color=col, pose=move(*xyz) @ rot)
    front = Pose((1,0,0, 0,0,-1, 0,1,0))
    back = Pose((1,0,0, 0,0,1, 0,-1,0))
    fringe = Pose((-1,0,0, 0,0,1, 0,1,0))
    left = Pose((0,1,0, 0,0,1, 1,0,0))
    right = Pose((0,-1,0, 0,0,1, -1,0,0))
    put('3958', 'black', (0,0,0))
    put('3010pzl','dark bluish grey',(0,-24,-30))
    put('3010pzl','dark bluish grey',(0,-24,10),spin(UP,180))
    put('3004pz3','light bluish grey',(0,-48,-30))
    put('22885','light bluish grey',(30,-64,-20),spin(UP,90))
    arm = put('22885','light bluish grey',(-30,-64,-20),spin(UP,-90))
    hand_pose = Pose((0,1,0, -1,0,0, 0,0,1))
    hand = m.attach('11476', to=arm.open[3], by=('hole',0), orient=hand_pose, color='tan')
    m.attach('30374', to=hand.clip[0], by=('bar',0), color='dark brown')
    put('3010','light bluish grey',(0,-48,10))
    put('3031','light bluish grey',(0,-72,0))
    for x in [-20,20]:
        put('22885','light bluish grey',(x,-112,-30))
    for x,angle in [(-30,-90),(30,90)]:
        put('22885','light bluish grey',(x,-112,0),spin(UP,angle))
    put('22885','light bluish grey',(0,-112,30),spin(UP,180))
    face=put('3020','tan',(0,-72,-48),front)
    put('2431','tan',(0,-62,-56),front)
    eyes=put('92593','tan',(0,-82,-56),front)
    for i in range(2):
        m.attach('98138pz1',to=eyes.stud[i],by=('tube',0),orient=front,color='black')
    # Forehead and bangs sit above the separate lower face.
    put('3710','reddish brown',(0,-102,-48),front)
    for x in [-30,10]:
        put('11477','reddish brown',(x,-112,-40),fringe)
    # Four curved slopes connect directly to the head supports.
    for x,a in [(-20,-90),(20,90)]:
        for z in [-20,20]:
            put('15068','reddish brown',(x,-112,z),spin(UP,a))
    # Long side locks and a solid back panel.
    for x,rot in [(-40,left),(40,right)]:
        for z in [-20,20]:
            put('15068','reddish brown',(x,-92,z),rot)
    put('3020','reddish brown',(0,-92,48),back)
    return m


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png')
