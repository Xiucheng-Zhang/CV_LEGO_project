"""A reduced logging truck: four wheels, green cab and yellow loading crane."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('logging_truck')
    # Two rails carry the axles; the cab and crane bracket join the rails.
    rail = m.add('2465', color='black', pose=move(-10,-24,0) @ spin(UP,90))
    other = m.add('2465', color='black', pose=move(10,-24,0) @ spin(UP,90))
    for z in [-120,120]:
        for side, platform in [(-1,rail),(1,other)]:
            mount = m.attach('4488', to=platform.hole.near((side*10,0,z-10)),
                             by=('stud',0 if side==1 else 1),
                             orient=ID if side==1 else spin(UP,180),color='black')
            rim = m.attach('6014a', to=mount.hinge[0], by=('hinge',0), color='light bluish grey')
            m.attach('87697',to=rim.fixed[0],by=('fixed',0),color='rubber black')
    hood = m.attach('87609',to=rail.stud.near((-10,-24,-150)),by=('hole',4),orient=ID,color='green')
    glass = m.attach('4176',to=hood.stud[1],by=('hole',3),orient=ID,color='trans clear')
    m.attach('3032',to=glass.open[0],by=('hole',0),orient=ID,color='green')
    base = m.attach('93274',to=rail.stud.near((-10,-24,150)),by=('hole',1),orient=spin(UP,180),color='yellow')
    arm = m.attach('30387',to=base.open[2],by=('hole',0),
                   orient=spin((1,0,0),-90) @ spin(UP,-90),color='yellow')
    tip = m.attach('30387',to=arm.hinge[0],by=('hinge',1),orient=spin(UP,-90),color='yellow')
    end = m.attach('30396',to=tip.hinge[0],by=('hinge',0),orient=spin((1,0,0),90),color='yellow')
    bar = m.attach('30374',to=end.clip[0],by=('bar',0),slide=38,orient=spin((1,0,0),90),color='yellow')
    m.attach('92220',to=bar.bar[0],by=('clip',0),orient=spin(UP,90),slide=28,color='yellow')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
