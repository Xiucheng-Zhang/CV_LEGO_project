"""Reduced-piece Canada Post tractor trailer."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Canada Post truck')
    def put(p, c, x, y, z, turn=0):
        return m.add(p, color=c, pose=move(x,y,z) @ spin(UP,turn))
    # A narrow, overlapping plate chassis connects the tractor and trailer.
    put('3034','black',-50,-16,-10,90)
    put('3034','black',-50,-24,30,90)
    put('3022','black',-50,-24,-70)
    put('3034','black',-50,-16,150,90)
    put('3022','black',-50,-24,150)
    put('3680c01','light grey',-50,-32,150)
    # Three complete wheel sets, all at the same ground height.
    for z in [-70,110,290]:
        axle=put('4600','light grey',-50,-8,z)
        for i in range(2):
            rim=m.attach('4624', to=axle.hinge[i], by=('hinge',0), color='light grey')
            m.add('4084', pose=rim.pose, color='black')
    # Cab, hood and grille retain the original silhouette and color bands.
    put('3032','red',-50,-32,10,90)
    put('3788','red',-50,-40,-70,180)
    put('3002','red',-50,-56,-80,90)
    put('3010','red',-50,-56,-40)
    put('3010','red',-50,-56,40)
    put('3822','red',-20,-56,-20)
    put('3821','red',-80,-56,-20)
    put('3021','blue',-50,-64,-60,90)
    put('3023b','blue',-80,-64,-30,90)
    put('3023b','blue',-20,-64,-30,90)
    # Rear roof holder needs a stud at each side; the long white plate spans it.
    put('3710','black',-50,-64,40)
    put('4214','white',-50,-112,40)
    put('3823','trans clear',-50,-112,-20)
    put('4213','white',-50,-120,10)
    put('3068b','white',-50,-72,-90)
    put('3069b','white',-50,-72,-60)
    put('4175','light grey',-50,-64,-100)
    for x in [-80,-20]:
        put('3024','trans yellow',x,-128,-20)
    # Original lamps mount to the hollow side studs of the light clips.
    put('4081a','red',-40,-32,-100,90)
    put('4081a','red',-60,-32,-100,-90)
    for x in [-80,-20]:
        m.add('6141', color='trans yellow',
              pose=move(x,-30,-110) @ spin((1,0,0),90))
        put('3957a','black',x,-40,60)
    # Shorter, full-height cargo body. Long side bricks replace many short ones.
    put('3029','white',-50,-40,230,90)
    for x in [-80,-20]:
        put('3008','white',x,-64,210,90)
        put('3008','white',x,-88,230,90)
        put('3008','white',x,-112,230,90)
        put('3009','white',x,-136,190,90)
        put('3622','white',x,-136,280,90)
    for y in [-64,-88,-112,-136]:
        put('3004','white',-50,y,140) if y in [-64,-136] else put('3010','white',-50,y,140)
    put('3001p0d','white',-50,-64,310,180)
    frame=put('3853','white',-50,-136,320,180)
    m.attach('3856',to=frame.hinge[0],by=('hinge',0),orient=spin(UP,-90),color='white')
    m.attach('3856',to=frame.hinge[5],by=('hinge',0),orient=spin(UP,90),color='white')
    put('3029','white',-50,-144,230,90)
    # Rear suspension support.
    put('3622','white',-60,-32,280,90)
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
