"""A reduced, fixed-wing Galactic Peace Keeper."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Galactic Peace Keeper — reduced')
    def add(p, c, xyz, rot=ID):
        return m.add(p, color=c, pose=move(*xyz) @ rot)
    turn = spin(UP, 90)
    back = spin(UP, 180)
    # Narrow keel, widening shoulders, and two crossmembers.
    add('3034', 'blue', (0, 0, -2), turn)
    add('4854', 'blue', (0, -24, -22), turn)
    add('4854', 'blue', (0, -24, 78), turn)
    add('3747a', 'blue', (0, -24, -72))
    for z in (-72, 88):
        add('3460', 'black', (0, -32, z))
    for x in (-30, 30):
        add('3666', 'black', (x, -32, -2), turn)
    # Nose and cockpit, with a two-brick canopy pedestal.
    nose = add('4856', 'black', (0, -48, -132), back)
    add('4859', 'black', (0, -56, -202))
    add('3039p23', 'blue', (0, -56, -92), back)
    add('3020', 'black', (0, -40, 18))
    add('3001', 'black', (0, -64, 18))
    add('3004', 'blue', (0, -88, 8))
    add('3710', 'black', (0, -96, 8))
    add('3710', 'blue', (0, -104, 8))
    hinge = add('4315', 'blue', (0, -112, 8))
    m.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    # The printed shoulder shells also act as long structural fairings.
    shell_rots = [Pose(rot=(-1,0,0, 0,0,1, 0,1,0)),
                  Pose(rot=(0,0,-1, -1,0,0, 0,1,0))]
    lamp_rot = Pose(rot=(1,0,0, 0,0,-1, 0,1,0))
    for x, shell, rot in zip((-60,60), ('2468p53','2468p54'), shell_rots):
        add('3794a', 'black', (x, -40, 88))
        holder = add('4070', 'blue', (x, -64, 88))
        panel = m.attach(shell, to=holder.open[0], by=('hole',0), orient=rot, color='black')
        cap = m.attach('3024', to=panel.open[0], by=('hole',0), orient=lamp_rot, color='blue')
        m.attach('6141', to=cap.stud[0], by=('tube',0), orient=lamp_rot, color='trans red')
    # Fixed lateral spars replace the original compound wing hinges.
    for sign in (-1,1):
        add('3666', 'black', (sign*80, -24, 28))
        rot = turn if sign < 0 else back
        wing = add('2450', 'blue', (sign*130, -32, 48), rot)
        mount = add('4733', 'black', (sign*130, -56, 28))
        m.attach('4589', to=mount.open[2], by=('tube',0), orient=lamp_rot, color='trans red')
        m.attach('6141', to=wing.stud.near((sign*150,-32,68)), by=('tube',0), orient=ID, color='trans red')
    # Rear cell carried by two headlight bricks using their rear sockets.
    for x in (-30,30):
        add('4070', 'blue', (x, -88, 28))
    def cage(p,c,xyz,rot):
        return add(p,c,(xyz[0],xyz[1],xyz[2]-8),Pose(rot=rot))
    rear = (1,0,0, 0,0,-1, 0,1,0)
    side_l = (0,0,-1, -1,0,0, 0,1,0)
    side_r = (0,0,1, 1,0,0, 0,1,0)
    cage('4854','blue',(0,-88,166),rear)
    for x in (-30,30):
        cage('3004','blue',(x,-88,158),side_l)
        cage('4590','black',(x,-88,190),side_r if x<0 else side_l)
    cage('2362ap53','black',(-30,-88,86),side_l)
    cage('2362ap54','black',(30,-88,86),side_r)
    window = cage('4033','blue',(0,-58,86),rear)
    m.attach('3855b',to=window.hinge[0],by=('hinge',0),orient=Pose(rot=rear),color='trans red')
    # Four distinct longitudinal red roof bars.
    for x in (-30,-10,10,30):
        cage('3957a','trans red',(x,-118,158),rear)
    cage('4623','black',(0,-58,158),rear)
    cage('4623','black',(0,-58,78),rear)
    latch = cage('4625','blue',(0,-58,70),(-1,0,0, 0,0,1, 0,1,0))
    m.attach('4857', to=latch.hinge[0], by=('hinge',0), orient=Pose(rot=(-1,0,0, 0,0,1, 0,1,0)), color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
