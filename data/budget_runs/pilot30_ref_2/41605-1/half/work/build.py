"""A compact, hollow-headed Thanos using only the original set's pieces."""
from math import sqrt
from brickagent import Assembly, Pose, move, spin, UP, check


def build():
    model = Assembly('Thanos — reduced pieces')
    # Original coordinate frame is retained for the torso and hollow head.
    # The shorter feet bring the upper body down three plates.
    def add(part, color, xyz, rot=(1,0,0,0,1,0,0,0,1)):
        x,y,z = xyz
        return model.add(part, color=color, pose=Pose(rot, (x,y+24,z)))
    I=(1,0,0,0,1,0,0,0,1)
    L=(0,0,1,0,1,0,-1,0,0)
    R=(0,0,-1,0,1,0,1,0,0)
    B=(-1,0,0,0,1,0,0,0,-1)
    front=(1,0,0,0,0,-1,0,1,0)
    back=(1,0,0,0,0,1,0,-1,0)
    left=(0,1,0,0,0,-1,-1,0,0)
    right=(0,-1,0,0,0,1,-1,0,0)
    # Six-by-six display plinth and two short gold-trimmed boots.
    model.add('3958', color='black', pose=move(0,-8,0))
    for x in (-30,30):
        model.add('3023b',color='black',pose=Pose(L,(x,-16,0)))
        for z in (-10,10):
            model.add('3024',color='pearl gold',pose=move(x,-24,z))
    # Torso, belt, and internal shoulder mounting.
    for z in (-20,20): add('3020','black',(0,-56,z))
    for y in (-80,-104): add('3010','dark blue',(0,y,30))
    add('3023b','medium lavender',(0,-80,-10))
    for x,r in ((-10,L),(10,R)): add('11211','red',(x,-104,0),r)
    add('3010py0','dark blue',(0,-104,-30))
    for y in (-64,-72): add('3022','pearl gold',(0,y,-20))
    add('3710','dark blue',(0,-80,-30))
    # Opposite corner collar plates tie the shell to the torso.
    for x,z in ((-20,-20),(20,20)): add('3022','pearl gold',(x,-112,z))
    # Hollow shell: the wall panels and crown bridge six SNOT supports.
    for z,r in ((-30,I),(30,B)): add('22885','light bluish grey',(0,-152,z),r)
    for x,r in ((-30,L),(30,R)):
        for y in (-152,-192): add('22885','light bluish grey',(x,y,0),r)
    for z in (-20,20): add('3020','medium lavender',(0,-200,z))
    for x in (-20,20):
        add('3020','medium lavender',(x,-152,-48),(0,0,1,1,0,0,0,1,0))
        add('3020','medium lavender',(x,-152,48),(0,0,-1,1,0,0,0,-1,0))
    add('87079','medium lavender',(0,-172,-56),front)
    add('92593','medium lavender',(0,-142,-56),front)
    add('2431pzi','medium lavender',(0,-122,-56),front)
    for x in (-30,30): add('98138pz0','black',(x,-142,-64),front)
    for x in (-20,20): add('3068b','medium lavender',(x,-172,56),back)
    for x,r in ((-48,left),(48,right)):
        for y in (-172,-132): add('87079','medium lavender',(x,y,0),r)
    # Simplified hinged hands; the right hand carries the Infinity Gauntlet.
    for sign in (-1,1):
        hr=left if sign<0 else (0,-1,0,0,0,-1,1,0,0)
        add('3023b','medium lavender',(sign*28,-94,0),hr)
        hinge=add('3937','black',(sign*52,-94,0),hr)
        c=sqrt(3)/2
        rr=(0,c,0.5,0,-0.5,c,1,0,0) if sign<0 else (0,-c,-0.5,0,-0.5,c,-1,0,0)
        hand=model.attach('6134',to=hinge.hinge[0],by=('hinge',0),orient=Pose(rr),color='medium lavender')
        if sign>0:
            bracket=model.attach('99780',to=hand.open[2],by=('hole',0),orient=hand.pose @ spin(UP,90),color='black')
            palm=model.attach('3022',to=bracket.stud[0],by=('hole',2),orient=hand.pose,color='pearl gold')
            model.attach('3069bpzj',to=bracket.open[0],by=('hole',0),orient=bracket.pose @ spin((1,0,0),90),color='pearl gold')
        else:
            model.attach('85984',to=hand.open[0],by=('hole',0),orient=hand.pose,color='medium lavender')
    return model


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('model.mpd')
