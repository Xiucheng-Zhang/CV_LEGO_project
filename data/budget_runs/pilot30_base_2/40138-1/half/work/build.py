"""A reduced-piece Christmas train with articulated engine, sweet wagon and coach."""
from brickagent import Assembly, ID, UP, Pose, move, spin

R = spin(UP, -90)
BACK = spin(UP, 180)
# Boiler faces forward (negative Z).
BOILER = Pose(rot=(1,0,0, 0,0,-1, 0,1,0))
FRONT = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))


def put(a, part, color, x=0, y=0, z=0, rot=ID):
    return a.add(part, color=color, pose=move(x,y,z) @ rot)


def chassis(a, length, mudguard, axle_z):
    put(a, '3034' if length == 8 else '3795', 'white', rot=R)
    for z in axle_z:
        guard = put(a, mudguard, 'red', z=z)
        axle = a.attach('4600', to=guard.hole[0], by=('stud',0), orient=ID, color='black')
        for end in range(2):
            a.attach('93595', to=axle.bar[end], by=('clip',0),
                     orient=spin(UP, -90 if end == 0 else 90),
                     slide=1 if end == 0 else -1, color='black')


def locomotive():
    a = Assembly('locomotive')
    chassis(a, 6, '60212', (-40,40))
    put(a, '3031', 'red', y=-8,z=-20)
    put(a, '3020', 'red', y=-8,z=40)
    for x in (-30,30):
        put(a, '3023b','red',x=x,y=-16,z=40,rot=R)
        put(a, '60592c01','red',x=x,y=-64,z=40,rot=R)
    put(a,'3031','red',y=-72,z=40)
    put(a,'88930','dark green',x=-20,y=-72,z=40,rot=R)
    put(a,'88930','dark green',x=20,y=-72,z=40,rot=spin(UP,90))
    # The boiler is carried on the vertical studs of the rear bracket.
    put(a,'3023b','white',y=-16,z=30)
    put(a,'3023b','white',y=-24,z=30)
    put(a,'99207','black',y=-32,z=30)
    for z in (-8,-32):
        put(a,'6143','red',y=-44,z=z,rot=BOILER)
    put(a,'99780','red',y=-54,z=-40,rot=FRONT)
    put(a,'3023b','red',y=-34,z=-40,rot=FRONT)
    put(a,'4032a','red',y=-44,z=-48,rot=FRONT)
    put(a,'4032a','dark green',y=-44,z=-56,rot=FRONT)
    put(a,'18674','white',y=-44,z=-64,rot=FRONT)
    lamp = put(a,'4740','pearl gold',y=-44,z=-72,rot=FRONT)
    a.attach('98138',to=lamp.open[0],by=('tube',0),orient=FRONT,color='trans clear')
    put(a,'15573','red',y=-76,z=-42)
    put(a,'3062b','red',y=-100,z=-42)
    nose = put(a,'93274','red',y=-16,z=-50)
    put(a,'3022','black',y=4,z=-72,rot=FRONT)
    for x in (-10,10):
        put(a,'61409b','black',x=x,y=4,z=-72,rot=FRONT)
    for x in (-30,30):
        a.attach('98138',to=nose.open.near((x,-6,-64)),by=('tube',0),color='trans clear')
    coupling = put(a,'63082','black',y=-16,z=60,rot=BACK)
    return a, coupling.ball[0]


def sweet_wagon():
    a = Assembly('sweet_wagon')
    chassis(a,6,'3788',(-40,40))
    for x in (-30,30):
        put(a,'3710','red',x=x,y=-8,rot=R)
        put(a,'6191','dark green',x=x,y=-40,rot=R)
    put(a,'3710','red',y=-8,z=-50)
    front=put(a,'3184','black',y=-16,z=-50)
    rear=put(a,'63082','black',y=-8,z=40,rot=BACK)
    for z,rot in [(-50,BACK),(50,ID)]:
        put(a,'4865b','red',y=-40 if z<0 else -32,z=z,rot=rot)
    # A bright cupcake and a tall striped candy cane remain as the cargo.
    put(a,'6141','white',x=-10,y=-8,z=-10)
    cup=put(a,'3062b','white',x=-10,y=-32,z=-10)
    a.attach('15470',to=cup.open[0],by=('tube',0),color='bright pink')
    candy=put(a,'6141','white',x=10,y=-8,z=10)
    for col in ('red','white','red','white'):
        candy=a.attach('6141',to=candy.stud[0],by=('tube',0),color=col)
    a.attach('6091',to=candy.stud[0],by=('hole',1),orient=ID,color='red')
    for x in (-30,30):
        for z in (-50,50):
            put(a,'6141','pearl gold',x=x,y=-24 if z<0 else -8,z=z)
    return a,front.ball[0],rear.ball[0]


def coach():
    a=Assembly('passenger_coach')
    chassis(a,8,'60212',(-40,40))
    for x in (-30,30):
        put(a,'3023b','red',x=x,rot=R)
        put(a,'3666','red',x=x,y=-8,rot=R)
        for z in (-20,20):
            put(a,'60592c01','red',x=x,y=-56,z=z,rot=R)
    front=put(a,'3184','black',y=-8,z=-70)
    put(a,'3710','red',y=-8,z=70)
    for z in (-70,70):
        put(a,'3633','pearl gold',y=-32,z=z)
    for x in (-20,20):
        put(a,'3795','red',x=x,y=-64,rot=R)
        for z in (-40,40):
            put(a,'15068','dark green',x=x,y=-64,z=z,rot=R if x<0 else spin(UP,90))
    put(a,'3020','red',y=-72)
    for x in (-30,30):
        for y in (-80,-88):
            put(a,'3023b','trans clear',x=x,y=y,rot=R)
    put(a,'3003','red',y=-96)
    for x in (-20,20):
        put(a,'15068','dark green',x=x,y=-88,rot=R if x<0 else spin(UP,90))
    return a,front.ball[0]


def build():
    model=Assembly('Christmas_train_105')
    engine,back=locomotive()
    lead=model.add(engine)
    wagon,front,back2=sweet_wagon()
    middle=model.attach(wagon,to=lead.connector(back),by=front,orient=spin(UP,-15))
    carriage,front2=coach()
    model.attach(carriage,to=middle.connector(back2),by=front2,orient=spin(UP,-30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
