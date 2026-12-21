"""105-piece Christmas train using only the original model's inventory.

Broad plates replace layered trim; all seven wheelsets and all three cars
remain. Coordinates are LDraw units, with negative Y pointing upward.
"""
from brickagent import Assembly, ID, UP, Pose, move, spin

R90 = spin(UP, 90)
R180 = spin(UP, 180)
R270 = spin(UP, 270)
BOILER = Pose((1,0,0, 0,0,-1, 0,1,0))
FRONT = Pose((-1,0,0, 0,0,1, 0,1,0))


def put(m, part, color, x=0, y=0, z=0, rot=ID):
    return m.add(part, color=color, pose=move(x,y,z) @ rot)


def running_gear(m, positions, guard='60212'):
    for z in positions:
        put(m, guard, 'red', z=z)
        axle = put(m, '4600', 'black', y=16, z=z)
        for side in [-1, 1]:
            # Seat on the axle bars with clearance from the mudguard skirts.
            wheel_rot = Pose((0,0,-side, side,0,0, 0,-1,0))
            m.attach('93595', to=axle.bar[0 if side<0 else 1], by=('clip',0),
                     orient=wheel_rot, slide=-0.5*side, color='black')


def locomotive():
    m = Assembly('locomotive')
    put(m,'3795','white',rot=R90)
    running_gear(m,[-40,20,60])
    put(m,'3023b','white',z=70)
    put(m,'3031','red',y=-8,z=-20)
    put(m,'3020','red',y=-8,z=60)
    put(m,'3710','red',y=-8,z=30)
    for x,rot in [(-30,R270),(30,R90)]:
        put(m,'3023b','red',x,-16,40,rot)
        put(m,'60592c01','red',x,-64,40,rot)
    put(m,'3031','red',y=-72,z=40)
    for x,rot in [(-20,R270),(20,R90)]:
        put(m,'88930','dark green',x,-72,40,rot)
    coupling=put(m,'63082','black',y=-16,z=60,rot=R180)
    put(m,'3023b','white',y=-16,z=30)
    put(m,'3023b','dark green',y=-24,z=30)
    put(m,'99207','black',y=-32,z=30)
    for z in [-8,-32]:
        put(m,'6143','red',y=-44,z=z,rot=BOILER)
    put(m,'99780','red',y=-54,z=-40,rot=FRONT)
    put(m,'3023b','red',y=-34,z=-40,rot=FRONT)
    put(m,'4032a','red',y=-44,z=-48,rot=FRONT)
    put(m,'4032a','dark green',y=-44,z=-56,rot=FRONT)
    put(m,'18674','white',y=-44,z=-64,rot=FRONT)
    put(m,'4740','pearl gold',y=-44,z=-72,rot=FRONT)
    put(m,'15573','red',y=-76,z=-42)
    put(m,'3062b','red',y=-100,z=-42)
    nose=put(m,'93274','red',y=-16,z=-50)
    for x in [-10,10]:
        m.attach('61409b',to=nose.open.near((x,-6,-64)),by=('hole',0),orient=FRONT,color='black')
    return m,coupling.ball[0]


def sweet_wagon():
    m=Assembly('sweet wagon')
    put(m,'3795','white',rot=R90)
    running_gear(m,[-40,40],'3788')
    for x in [-30,30]:
        put(m,'3666','red',x,-8,0,R90)
        put(m,'6191','dark green',x,-40,0,R90 if x>0 else R270)
    front=put(m,'3184','black',y=-16,z=-50)
    put(m,'3021','white',y=-8,z=30,rot=R90)
    rear=put(m,'63082','black',y=-16,z=40,rot=R180)
    for z in [-50,50]:
        put(m,'4865b','red',y=-40,z=z,rot=R180 if z<0 else ID)
    # Candy canes and ice cream are mounted to the wagon floor.
    for y in [-32, -56]:
        put(m,'3062b','white',-10,y,10)
    put(m,'6091','red',-10,-88,30)
    put(m,'3070b','red',-10,-88,30)
    put(m,'3062b','white',10,-24,-10)
    put(m,'15470','bright pink',10,-24,-10)
    return m,front.ball[0],rear.ball[0]


def coach():
    m=Assembly('passenger coach')
    put(m,'3034','white',rot=R90)
    running_gear(m,[-40,40])
    for x in [-30,30]:
        put(m,'3460','red',x,-8,0,R90)
        for z in [-20,20]:
            put(m,'60592c01','red',x,-56,z,R90 if x>0 else R270)
    for x in [-20,20]:
        put(m,'3795','red',x,-64,0,R90)
        for z in [-40,40]:
            put(m,'15068','dark green',x,-64,z,R90 if x>0 else R270)
    put(m,'3020','red',y=-72)
    put(m,'3003','red',y=-96)
    for x in [-30,30]:
        for y in [-80,-88]:
            put(m,'3023b','trans clear',x,y,0,R90)
    for x in [-20,20]:
        put(m,'15068','dark green',x,-88,0,R90 if x>0 else R270)
    for z in [-50,50]:
        put(m,'3004','dark green',y=-24,z=z)
        put(m,'3065','trans clear',y=-48,z=z)
        put(m,'3023b','dark green',y=-56,z=z)
    for z in [-70,70]:
        put(m,'3023b','red',y=-8,z=z)
        put(m,'3633','pearl gold',y=-40 if z<0 else -32,z=z)
    front=put(m,'3184','black',y=-16,z=-70)
    return m,front.ball[0]


def build():
    """Return the connected train without rendering or writing any files."""
    model=Assembly('Christmas train — fewer pieces')
    engine,tail=locomotive()
    a=model.add(engine)
    wagon,head,tail2=sweet_wagon()
    b=model.attach(wagon,to=a.connector(tail),by=head,orient=spin(UP,-15))
    car,head2=coach()
    model.attach(car,to=b.connector(tail2),by=head2,orient=spin(UP,-30))
    return model


if __name__=='__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
