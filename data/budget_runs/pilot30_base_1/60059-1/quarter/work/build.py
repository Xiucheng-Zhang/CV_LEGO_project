from math import sqrt
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Reduced logging truck')
    turn = spin(UP, 90)
    # The green bed bridges two long chassis plates.
    m.add('3832', color='dark bluish grey', pose=move(0,8,-100) @ turn)
    m.add('3832', color='dark bluish grey', pose=move(0,8,100) @ turn)
    deck = m.add('3032', color='green')
    for z in (-160, 120, 180):
        for side in (-1, 1):
            mount = m.add('4488', color='black', pose=move(side*20,0,z) @ spin(UP, 180 if side < 0 else 0))
            rim = m.attach('6014a', to=mount.hinge[0], by=('hinge',0), orient=spin(UP, 90 if side > 0 else -90), color='light bluish grey')
            m.attach('87697', to=rim.fixed[0], by=('fixed',0), color='rubber black')
    # Six-stud cab, with full windscreen and curved green roof.
    m.add('3004', color='blue', pose=move(-10,-24,-160) @ turn)
    for z in (-180,-140):
        m.add('32001', color='black', pose=move(0,-32,z))
    for stem,x in [('3821',-50),('3822',50)]:
        m.add(stem, color='green', pose=move(x,-56,-190))
    m.add('4176', color='trans clear', pose=move(0,-104,-190))
    for x in (-20,20):
        m.add('87544', color='green', pose=move(x,-104,-130))
    m.add('52031', color='green', pose=move(0,-120,-130))
    # A broad green load bed and its tall logging stakes.
    for x in (-50,50):
        m.attach('87617', to=deck.stud.near((x,0,-30)), by=('tube',0), orient=spin(UP, 90 if x>0 else -90), color='black')
    # Crane mast and articulated boom.
    mast = m.add('3941', pose=move(0,-24,180), color='yellow')
    mast = m.attach('3941', to=mast.stud[0], by=('hole',0), orient=ID, color='yellow')
    base = m.attach('6232', to=mast.stud[0], by=('hole',0), orient=ID, color='yellow')
    m.attach('4079', to=base.stud[0], by=('hole',0), orient=ID, color='blue')
    blockrot = Pose(rot=(0,0,-1, 1,0,0, 0,-1,0))
    block = m.attach('63869', to=base.pin[0], by=('socket',1), orient=blockrot, color='light bluish grey')
    axle = m.attach('32062', to=block.cross[0], by=('axle',0), color='red')
    pivotrot = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    pivot = m.attach('30552', to=axle.axle[0], by=('cross',0), orient=pivotrot, slide=20, color='black')
    s = sqrt(0.5)
    armrot = Pose(rot=(0,0,1, -s,s,0, -s,-s,0))
    arm = m.attach('30387', to=pivot.hinge[0], by=('hinge',1), orient=armrot, color='yellow')
    arm2 = m.attach('30387', to=arm.hinge[0], by=('hinge',1), orient=spin(UP,-90), color='yellow')
    endrot = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    end = m.attach('30396', to=arm2.hinge[0], by=('hinge',0), orient=endrot, color='yellow')
    holder = m.attach('92280', to=end.open[0], by=('hole',0), orient=Pose(rot=(0,0,1, 1,0,0, 0,1,0)), color='light bluish grey')
    bar = m.attach('30374', to=holder.clip[0], by=('bar',0), color='yellow')
    for offset,angle in [(-30,0),(30,180)]:
        m.attach('92220', to=bar.bar[0], by=('clip',0), slide=offset, orient=spin(UP,angle), color='yellow')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
