"""A reduced-parts version of the classic red helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Helicopter')
    def add(p, x, y, z, angle=0, color='red'):
        return m.add(p, pose=move(x,y,z) @ spin(UP,-angle), color=color)

    # Belly and the sloped underside of the cabin.
    add('3036',0,0,0)
    for z in (-40,0,40):
        add('3660b',-70,-24,z,90)
    for z in (-40,40):
        add('3660b',70,-24,z,-90)
    add('3001',40,-24,0,90)
    add('3001',60,-48,0,90)
    for z in (-50,50):
        add('3010',0,-24,z)
        add('3010p04',0,-48,z,180 if z>0 else 0,'light grey')
        add('3010',0,-72,z)
        add('3039',50,-72,40 if z>0 else -40,-90)
    # Large clear parts retain the wraparound windshield with only five pieces.
    for z in (-40,0,40):
        add('3678a',-70,-72,z,90,'trans clear')
    add('3939',-30,-96,0,90,'trans clear')
    add('3939',-10,-96,0,-90,'trans clear')

    # Central mast and long, two-stud-wide tail boom.
    add('3004',50,-72,0,90)
    add('3004',70,-72,0,90)
    add('3020',80,-80,0,color='light grey')
    for z in (-10,10):
        add('3008',180,-72,z)
    add('3020',260,-48,0)
    add('3747a',290,-72,0,-90)
    add('3022',320,-80,0)
    tail_fin=add('3298',310,-104,0,90)

    add('3747a',50,-104,0,90)
    add('3003',20,-128,0)
    add('3298',50,-128,0,-90)
    add('3298',90,-104,0,-90)
    mast=add('3005',30,-152,10)
    rotor=m.attach('3461',to=mast.stud[0],by=('hole',9),orient=spin(UP,30),color='yellow')
    # Broad blades use a single upper spar across three lower plates.
    blades=Assembly('main rotor blades')
    for sign in (-1,1):
        blades.add('3795',pose=move(sign*70,-28,10),color='red')
        blades.add('3020',pose=move(sign*170,-28,10),color='red')
        blades.add('3020',pose=move(sign*250,-28,10),color='red')
        blades.add('3460',pose=move(sign*170,-36,0),color='red')
        blades.add('3023b',pose=move(sign*270,-36,20),color='light grey')
    m.add(blades,pose=rotor.pose)

    # A stud-mounted yellow tail rotor sits above the tail fin.
    tail_rotor=m.attach('3461',to=tail_fin.stud[0],by=('hole',9),orient=ID,color='yellow')
    m.attach('3024',to=tail_rotor.stud[5],by=('hole',0),orient=ID,color='trans yellow')

    # Twin skids are joined to the belly by crosswise plates.
    for x in (-30,50):
        add('3666',x,8,0,90)
    for z in (-50,50):
        for x in (-30,50):
            add('3005',x,16,z)
        add('3008',0,40,z)
        add('3666',0,64,z,color='light grey')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
