"""Reduced-piece classic red helicopter."""
from brickagent import Assembly, UP, move, spin


def build():
    m = Assembly('helicopter')
    def add(part, x, y, z, color='red', angle=0):
        return m.add(part, color=color, pose=move(x,y,z) @ spin(UP,-angle))

    # Broad cabin floor and a hollow, glazed cabin.
    add('3036', -20, 0, 0)
    add('3010', -90,-24,-20, angle=90)
    add('3004', -90,-24,40, angle=90)
    add('3010', -90,-48,-20, 'trans clear',90)
    add('3004', -90,-48,40, 'trans clear',90)
    for z in (-50,50):
        add('3010',0,-24,z)
        add('3010',-40,-48,z,'light grey')
        add('3010p04',40,-48,z,'light grey',180 if z==50 else 0)
        add('3010',0,-72,z)
        add('3622',10,-96,z)
        add('3039',50,-96,z/50*40,angle=-90)
    for z in (-40,0,40):
        add('3678a',-70,-96,z,'trans clear',90)
    add('3939',-30,-120,0,'trans clear',90)
    add('3939',-10,-120,0,'trans clear',-90)

    # Central column carries the engine, rotor and cantilevered tail.
    add('3004',50,-24,0,angle=90)
    add('3004',50,-48,0,angle=90)
    add('3001',40,-72,0)
    add('3001',80,-96,0)
    add('3020',100,-104,0,'light grey')
    add('3666',50,-104,0,angle=90)
    add('3003',60,-128,0)
    add('3298',90,-128,0,angle=-90)
    hub = add('3004',60,-152,-10)

    # Long two-stud tail with a stud-mounted yellow auxiliary rotor.
    for z in (-10,10):
        add('3008',200,-96,z)
    add('3020',280,-72,0)
    add('3747a',310,-96,0,angle=-90)
    add('3481',320,-104,0,angle=-90)
    add('3298',310,-128,0,angle=90)
    tail_cap = add('3004',330,-128,0,angle=90)
    m.attach('3461',to=tail_cap.stud[0],by=('hole',9),color='yellow',orient=spin(UP,0))

    # Twin landing runners, each supported by a pair of legs.
    for z in (-70,70):
        for x in (-50,50):
            add('3665a',x,8,z,angle=0 if z>0 else 180)
        add('3008',-20,32,z)
        add('3666',20,56,z,'light grey')

    # Overlapping plates make two broad, rigid rotor blades.
    rotor = Assembly('main rotor')
    rotor_hub = rotor.add('3461',color='yellow')
    for sign in (-1,1):
        for part,x,y,z in [('3666',70,-28,0),('3460',210,-28,0),
                           ('3020',290,-20,10),('3020',210,-20,10),
                           ('3795',110,-20,10)]:
            rotor.add(part,color='red',pose=move(sign*x,y,sign*z))
    m.attach(rotor,to=hub.stud[0],by=rotor_hub.hole[9],orient=spin(UP,30))
    return m


if __name__ == '__main__':
    from brickagent import check, connections
    model = build()
    check(model)
    print('Connected components:',len(connections(model).components))
    model.write('model.mpd')
