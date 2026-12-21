"""A reduced Thanos with a hollow head and simplified articulated hands."""
from math import cos, sin, radians

from brickagent import Assembly, Pose, ID, UP, spin, move, check


def build():
    m = Assembly('Thanos reduced')
    def put(stem, color, xyz, rot=ID):
        return m.add(stem, color=color, pose=move(*xyz) @ rot)
    def matrix(values):
        return Pose(rot=tuple(values))
    # One display base and two short gold-topped boots.
    put('3958', 'black', (0,-8,0))
    for x in (-30,30):
        put('3023b','black',(x,-16,-40),spin(UP,90))
    for x in (-30,30):
        for z in (-50,-30):
            put('3024','pearl gold',(x,-24,z))
    for x in (-20,20):
        put('3022','dark blue',(x,-32,20))
    put('3020','black',(0,-32,-20))
    # Two layers of armor. The printed chest retains the gold collar.
    put('3010','dark blue',(0,-56,30))
    put('3941','lime',(0,-56,0))
    for y in (-40,-48,-56):
        put('3710','dark blue',(0,y,-30))
    put('3010','dark blue',(0,-80,30))
    put('3010py0','dark blue',(0,-80,-30))
    shoulders=[]
    for x,angle in ((-10,-90),(10,90)):
        shoulders.append(put('11211','red',(x,-80,0),spin(UP,angle)))
    # A narrow internal column supports the upper ring of the large hollow head.
    put('22885','light bluish grey',(0,-120,-10))
    put('3020','black',(0,-128,0))
    put('22885','light bluish grey',(0,-168,-30))
    put('22885','light bluish grey',(0,-168,30),spin(UP,180))
    for x,angle in ((-30,-90),(30,90)):
        put('22885','light bluish grey',(x,-168,0),spin(UP,angle))
    for z in (-20,20):
        put('3020','medium lavender',(0,-176,z))
    # Upright front/back plates bridge the open lower half of the head.
    front_plate=matrix([0,0,1,1,0,0,0,1,0])
    back_plate=matrix([0,0,-1,1,0,0,0,-1,0])
    front=matrix([1,0,0,0,0,-1,0,1,0])
    for x in (-20,20):
        put('3020','medium lavender',(x,-128,-48),front_plate)
        put('3020','medium lavender',(x,-128,48),back_plate)
    put('87079','medium lavender',(0,-148,-56),front)
    eyes=put('92593','medium lavender',(0,-118,-56),front)
    put('2431pzi','medium lavender',(0,-98,-56),front)
    for stud in eyes.stud:
        m.attach('98138pz0',to=stud,by=('tube',0),orient=front,color='black')
    for x,rot in ((-48,matrix([0,1,0,-1,0,0,0,0,1])),
                  (48,matrix([0,-1,0,1,0,0,0,0,1]))):
        for z in (-20,20):
            put('87079','medium lavender',(x,-128,z),rot)
    # Hinge slabs carry a purple fist and the larger gold gauntlet.
    for i,shoulder in enumerate(shoulders):
        side = -1 if i == 0 else 1
        ori=matrix([0,-side,0,0,0,-1,side,0,0])
        mount=m.attach('3023b',to=shoulder.open[0],by=('hole',1),orient=matrix([0,-side,0,0,0,1,-side,0,0]),color='medium lavender')
        hinge=m.attach('3937',to=mount.stud[1],by=('hole',0),orient=ori,color='black')
        c, s = cos(radians(15)), sin(radians(15))
        hand_ori=matrix([0,-side*c,-side*s,0,-s,c,-side,0,0])
        hand=m.attach('6134',to=hinge.hinge[0],by=('hinge',0),orient=hand_ori,color='medium lavender')
        if side==-1:
            for j in (0,1):
                m.attach('85984',to=hand.open[j],by=('hole',0),orient=hand.pose,color='medium lavender')
        else:
            gold=m.attach('3022',to=hand.open[0],by=('hole',0),orient=hand.pose,color='pearl gold')
            bracket=m.attach('99780',to=gold.stud[0],by=('hole',0),orient=gold.pose,color='black')
            m.attach('3069bpzj',to=bracket.open[0],by=('hole',0),color='pearl gold')
            m.attach('2412b',to=bracket.stud[0],by=('hole',0),orient=bracket.pose,color='pearl gold')
            m.attach('15070',to=gold.stud[1],by=('hole',0),orient=gold.pose @ spin(UP,180),color='pearl gold')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
