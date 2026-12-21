"""A 48-piece Island Hopper using only the original part/color inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    m = Assembly('Island Hopper — reduced')
    def put(stem, color, x, y, z, angle=0):
        return m.add(stem, color=color, pose=move(x,y,z) @ spin(UP,angle))

    # Broad, tapered boat hull and its white waterline.
    put('3032','black',0,0,0)
    put('50303','black',0,0,-110)
    put('50303','black',0,0,110,180)
    put('2626','white',0,-24,-140)
    put('2626','white',0,-24,140,180)
    for x in (-50,50):
        put('3008','white',x,-24,0,90)
    put('3002','red',0,-48,-110,90)
    for x,z in [(40,-110),(20,-170)]:
        put('6565','red',x,-48,z)
        put('6564','red',-x,-48,z)
    put('2437','trans brown',0,-80,-90)

    # Cabin sides carry the wing roots.
    for x in (-50,50):
        put('2377','red',x,-72,0,90 if x<0 else -90)
    for x in (-80,80):
        put('3032','light grey',x,-80,0,90)
    put('3008','white',0,-72,-50)
    put('4213','light grey',0,-80,-20)
    put('3031','light grey',0,-88,-60)
    put('32083','light grey',0,-104,40)
    put('4857','light grey',0,-104,140,180)
    put('2431','light grey',-10,-112,100,90)
    put('3039','light grey',-10,-104,220,-90)
    put('3039','light grey',10,-104,220,90)

    # Long wings, with red nacelles and working pin-mounted propellers.
    for side,stem in [(-1,'30355'),(1,'30356')]:
        put(stem,'light grey',side*240,-80,0,side*90)
        put('3795','red',side*120,-88,0,90)
        motor=put('3700','blue',side*120,-112,-50)
        pin=m.attach('3673',to=motor.socket[0],by=('pin',0),color='light grey')
        m.attach('30332',to=pin.pin[1],by=('socket',0),orient=spin((0,0,1),-120),color='brown')
        put('3004','red',side*120,-112,50)
        put('3795','red',side*120,-120,0,90)

    # Rising aft fuselage and horizontal stabilizer.
    put('3003','white',0,-48,120)
    put('3795','red',0,-56,140,90)
    put('4856','red',0,-80,210)
    put('4856','red',0,-104,290)
    put('3037','light grey',10,-136,280,90)
    put('3037','light grey',-10,-136,280,-90)
    put('2413','light grey',-90,-112,320,-90)
    put('2413','light grey',90,-112,320,90)
    put('6239','black',0,-144,310)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
