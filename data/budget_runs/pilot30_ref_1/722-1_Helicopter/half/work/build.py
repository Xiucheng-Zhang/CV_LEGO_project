"""A lighter version of the classic red helicopter."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('helicopter')
    def add(part, x, y, z, color='red', turn=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # Cabin floor and two skids, with four short struts.
    add('3036',0,0,0)
    for z in (-50,50):
        for x in (-30,50):
            add('3005',x,8,z)
        add('3008',0,32,z)
        add('3666',-20,56,z,'light grey')
        add('3710',80,56,z,'light grey')

    # Lower glazing and the grey waist stripe.
    add('3010',-70,-24,-20,'trans clear',-90)
    add('3004',-70,-24,40,'trans clear',-90)
    for z in (-50,50):
        add('3010p04',20,-24,z,'light grey',180 if z>0 else 0)
        add('3010',0,-48,z)
        add('3010',0,-72,z)
        add('3039',50,-72,z-10 if z>0 else z+10,turn=90)
    add('3001',40,-24,0,turn=-90)
    add('3001',60,-48,0,turn=-90)
    add('3004',70,-72,0,turn=-90)
    add('3660b',70,-24,0,turn=90)
    add('3747a',90,-48,0,turn=90)
    for z in (-40,0,40):
        add('3678a',-50,-72,z,'trans clear',-90)
    add('3939',-10,-96,0,'trans clear',-90)
    add('3939',10,-96,0,'trans clear',90)

    # Main rotor pylon and its tapered trailing fairing.
    add('3004',70,-96,0,turn=-90)
    add('3298',50,-120,0,turn=90)
    add('3003',60,-144,0)

    # Long twin-brick boom and yellow tail rotor.
    for z in (-10,10):
        add('3008',200,-72,z)
    add('3020',280,-80,0)
    add('3022',320,-88,0)
    add('3298',310,-112,0,turn=-90)
    add('3020',280,-48,-40,turn=-90)
    tail_hub = add('3004',330,-112,0,turn=-90)
    model.attach('3461', to=tail_hub.stud[1], by=('hole',9), orient=spin(UP,45), color='yellow')
    add('3665a',290,-40,-10,turn=-90)

    # The broad, stagger-jointed two-blade rotor.
    rotor=Assembly('main_rotor')
    def blade(part,x,y,z,color='red'):
        return rotor.add(part,color=color,pose=move(x,y,z))
    blade('3461',0,0,0,'yellow')
    for s in (-1,1):
        blade('3024',0,-28,s*40,'light grey')
        blade('3666',s*70,-28,0)
        blade('3460',s*210,-28,0)
        blade('3023b',s*310,-28,0,'light grey')
        blade('3795',s*110,-20,s*10)
        blade('3020',s*210,-20,s*10)
        blade('3020',s*290,-20,s*10)
    model.add(rotor,pose=move(50,-140,10) @ spin(UP,30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
