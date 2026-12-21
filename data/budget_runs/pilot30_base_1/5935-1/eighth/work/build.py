"""A compact, 24-piece twin-engine Island Hopper."""
from brickagent import Assembly, UP, move, spin


def build():
    """Return one connected aircraft using only the original inventory."""
    m = Assembly('Island Hopper — 24 pieces')
    def put(p, c, x, y, z, yaw=0):
        return m.add(p, color=c, pose=move(x,y,z) @ spin(UP,yaw))

    # The two molded boat halves retain the flying boat's white keel.
    put('2626','white',0,0,-60)
    put('2626','white',0,0,60,180)
    for side in (-1, 1):
        put('3795','red',20 * side,-8,0,90)
        put('2377','red',30 * side,-56,0,90)
    for x in (-60,60):
        put('3032','light grey',x,-64,0)
    put('6564','red',-20,-24,-90)
    put('6565','red',20,-24,-90)
    put('2437','trans brown',0,-56,-50)

    # Broad swept wings and the two red engine fairings.
    put('30355','light grey',-220,-72,0,-90)
    put('30356','light grey',220,-72,0,90)
    for x in (-140,140):
        put('3795','red',x,-80,-20,90)
        engine = put('2458','dark grey',x,-104,-70)
        m.attach('30332',color='brown',to=engine.pin[0],by=('socket',0),
                 orient=spin((0,0,1),-120))

    # A pair of long white bricks makes the raised tail boom.
    for x in (-10,10):
        put('3008','white',x,-88,100,90)
    put('2413','light grey',-90,-96,160,-90)
    put('2413','light grey',90,-96,160,90)
    put('6239','black',0,-104,150)
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
