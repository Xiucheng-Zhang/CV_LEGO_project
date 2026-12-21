from brickagent import Assembly, Pose, check, connections, parts

I = (1,0,0, 0,1,0, 0,0,1)
R = (0,0,1, 0,1,0, -1,0,0)
L = (0,0,-1, 0,1,0, 1,0,0)
B = (-1,0,0, 0,1,0, 0,0,-1)


def build():
    """Build the 51-piece tanker using only the original inventory."""
    model = Assembly('Shell tanker simplified')
    def add(p, c, x,y,z, r=I):
        return model.add(p, color=c, pose=Pose(r, (x,y,z)))

    # Two long chassis plates, tied together by the yellow tank floor.
    add('3034','black',70,-40,-20,R)
    add('3832','black',70,-40,240,R)
    add('3795','yellow',70,-48,100,R)
    add('3660b','yellow',70,-72,90)
    add('3020','black',70,-56,-60,R)

    # Three axles retain all six original tyres.
    for z in (-60,60,280):
        add('122c01','black',70,-32,z,B)
        add('4084','black',38,-26,z,L)
        add('4084','black',102,-26,z,R)

    # Cab: printed doors, glass, hinged roof, and a simplified yellow nose.
    add('3020','black',70,-48,-60,R)
    add('4211','red',70,-72,-60)
    add('3821p60','white',40,-96,-70)
    add('3822p60','white',100,-96,-70)
    add('3010','white',70,-96,-10)
    add('3010','yellow',70,-88,-90)
    add('4175','black',70,-96,-90)
    add('3823','trans clear',70,-144,-70)
    add('4214','white',70,-144,-10)
    add('4213','white',70,-152,-40)

    # Sparse inverted supports save parts beneath the continuous tank shell.
    for z in (80,200,300):
        add('3660b','yellow',60,-96,z,R)
        add('3660b','yellow',80,-96,z,L)
    for x in (40,100):
        add('3460','red',x,-104,120,L)
        add('3666','red',x,-104,260,L)
        add('3009','white',x,-128,120,L)
        add('3009','white',x,-128,280,L)
    add('3010','white',70,-128,50,B)
    add('3004','white',70,-128,330)
    add('3001','white',70,-128,200)
    for x,r in ((60,R),(80,L)):
        for z in (80,160,300):
            add('3037','white',x,-152,z,r)
        add('3038','white',x,-152,230,r)
    for z in (120,260):
        add('4032a','black',70,-160,z,R)
    return model


if __name__ == '__main__':
    model = build()
    print('Pieces:', len(parts(model)))
    print('Components:', len(connections(model).components))
    check(model)
    model.write('model.mpd')
