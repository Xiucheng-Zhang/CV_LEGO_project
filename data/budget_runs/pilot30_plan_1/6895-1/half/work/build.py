"""A rigid, reduced-piece version of the blue and black police rover."""
from brickagent import Assembly, ID, UP, move, spin, connectors


def builder(assembly):
    """Seat grid-designed parts through matching authored stud connections."""
    placed = []
    def put(stem, color, x=0, y=0, z=0, orient=ID):
        pose = move(x, y, z) @ orient
        for source_type, target_types in [('hole', ('stud', 'open')), ('tube', ('stud', 'open')), ('stud', ('hole', 'tube')), ('open', ('hole', 'tube'))]:
            for i, source in enumerate(connectors(stem, source_type)):
                point = pose(source.at)
                axis = pose.dir(source.axis)
                for old in placed:
                    for target_type in target_types:
                        for target in getattr(old, target_type):
                            if max(abs(a-b) for a,b in zip(point,target.at)) < .001 and max(abs(a-b) for a,b in zip(axis,target.axis)) < .001:
                                item = assembly.attach(stem, to=target, by=(source_type,i), orient=orient, color=color)
                                placed.append(item)
                                return item
        item = assembly.add(stem, pose=pose, color=color)
        placed.append(item)
        return item
    return put


def rear_compartment():
    pod = Assembly('police compartment')
    put = builder(pod)
    base = put('4854', 'blue')
    for x, part, angle in [(-30,'2362ap53',90),(30,'2362ap54',-90)]:
        put('3004', 'blue', x,-8,0,spin(UP,angle))
        put(part,'black',x,-80,0,spin(UP,angle))
        put('3023b','blue',x,-88,0,spin(UP,angle))
        put('3023b','blue',x,-96,0,spin(UP,angle))
        put('3023b','blue',x,-104,0,spin(UP,angle))
        put('3023b','blue',x,-112,0,spin(UP,angle))
    window = put('4033','blue',0,-72,-30)
    pod.attach('3855b',to=window.hinge[0],by=('hinge',0),orient=ID,color='trans red')
    front = put('4857','blue',0,-120,0)
    for x in [-30,-10,10,30]:
        put('3957a','trans red',x,-8,30)
    put('3068b','black',0,-128,0)
    support = put('4623','black',20,-96,-30)
    # Rear face has two pairs of dark round fittings.
    for x in [-30,30]:
        put('4590','black',x,24,0,spin(UP,90))
    return pod, support.bar[0]


def build():
    model = Assembly('Reduced Spy-Trak')
    put = builder(model)
    quarter = spin(UP,90)
    # Two rigid axle platforms, with the original four deep-tread wheels.
    for z, color in [(-100,'black'),(100,'blue')]:
        platform = put('3032',color,0,-8,z)
        for side in [-1,1]:
            mount = put('2444',color,side*60,0,z, ID if side==1 else spin(UP,180))
            pin = model.attach('3673',to=mount.socket[0],by=('pin',0),orient=ID if side==1 else spin(UP,180),color='light grey')
            model.attach('2515a',to=pin.pin[1],by=('socket',0),orient=spin(UP,side*90),color='black')
    put('3034','black',0,-16,0,quarter)
    # Lowered cockpit floor and pointed nose.
    put('3021','black',0,-16,-150,quarter)
    floor=put('4732','black',0,-24,-240)
    put('4859','black',0,-32,-300)
    for x in [-10,10]:
        put('73587p01','black',x,-8,-230)
    for y in [-16,-24,-32]:
        put('3020','black',0,y,-100)
    put('3001','blue',0,-56,-100)
    put('3037','blue',0,-80,-110,spin(UP,180))
    hinge=put('4315','black',0,-88,-110)
    model.attach('2507',to=hinge.hinge[0],by=('hinge',0),orient=ID,color='trans red')
    # Low central deck with two conspicuous printed slopes.
    put('3020','blue',0,-24,-40)
    for x,angle in [(-10,-90),(10,90)]:
        put('3298p53','black',x,-40,0,spin(UP,angle))
    # A raised pad connects the radio and round fittings to the middle deck.
    for x,angle in [(-30,90),(30,-90)]:
        put('3024','black',x,-32,-50)
        put('3040b','black',x,-56,-50)
        put('3963','black',x,-80,-50,spin(UP,angle))
    put('3024','blue',30,-96,-110)
    radio_holder=put('4085b','blue',30,-104,-110,spin(UP,180))
    model.attach('3962a',to=radio_holder.clip[0],by=('bar',0),orient=ID,color='black')
    for x in [-30,30]:
        put('6141','trans red',x,-88,-50)
    # A bar connection under the pod replaces its many articulated supports.
    put('3023b','black',0,-16,90)
    mount=put('3700','black',0,-40,90)
    holder=put('4081b','blue',10,-48,90,quarter)
    pod, bar = rear_compartment()
    model.attach(pod,to=holder.clip[0],by=bar,orient=spin((1,0,0),90),slide=-8)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
