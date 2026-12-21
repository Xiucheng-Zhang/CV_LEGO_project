"""A reduced-piece Canada Post tractor and box trailer."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Canada Post truck — simplified')
    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # Three wheel sets, connected by a lightweight overlapping plate chassis.
    for z in (-70, 130, 370):
        axle = put('4600','light grey',-50,-8,z)
        for i in range(2):
            rim = m.attach('4624',to=axle.hinge[i],by=('hinge',0),color='light grey')
            m.add('4084',pose=rim.pose,color='black')
    put('3020','black',-50,-16,-70,90)
    put('3034','black',-50,-24,-10,90)
    put('3034','black',-50,-16,110,90)
    put('3622','white',-40,-32,360,90)

    # The cab retains its original doors, windshield, bonnet and roof.
    put('3032','red',-50,-32,10,90)
    put('3788','red',-50,-40,-70,180)
    put('3010','red',-50,-56,-40)
    put('3010','red',-50,-56,40)
    put('3002','red',-50,-56,-80,90)
    put('3822','red',-20,-56,-20)
    put('3821','red',-80,-56,-20)
    for x in (-80,-20):
        put('3023b','blue',x,-64,-30,90)
        put('4085a','blue',x,-64,40,180)
    put('3823','trans clear',-50,-112,-20)
    holder=put('4214','white',-50,-112,40)
    m.attach('4213',to=holder.hinge[0],by=('hinge',0),orient=ID,color='white')
    put('3021','blue',-50,-64,-60,90)
    put('4175','light grey',-50,-64,-100)
    put('3068b','white',-50,-72,-90)
    for x in (-80,-20):
        put('3024','trans yellow',x,-128,-20)

    # Fixed fifth wheel keeps the entire vehicle in a single connected assembly.
    put('3022','black',-50,-24,150)
    put('3680c01','light grey',-50,-32,150)
    put('3029','white',-50,-40,250,90)

    # Four staggered courses; the long stock bricks replace short wall pieces.
    for row in range(4):
        y=-64-24*row
        for x in (-80,-20):
            if row % 2 == 0:
                put('3008','white',x,y,210,90) # z=130..290
                put('3009','white',x,y,350,90) # z=290..410
            else:
                put('3009','white',x,y,210,90) # z=150..270
                put('3008','white',x,y,350,90) # z=270..430
        put('3004' if row%2==0 else '3010','white',-50,y,140)
    put('3001p0d','white',-50,-64,430,180)
    frame=put('3853','white',-50,-136,440,180)
    for i, angle in ((0,-90),(5,90)):
        m.attach('3856',to=frame.hinge[i],by=('hinge',0),orient=spin(UP,angle),color='white')
    put('3031','white',-50,-144,170)
    put('3029','white',-50,-144,330,90)
    return m


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
