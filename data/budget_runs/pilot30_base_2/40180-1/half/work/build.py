"""A compact Bricktober theater, preserving the marquee and masonry facade."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    m = Assembly('Bricktober Theater — reduced')
    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # One common foundation; the ground-floor wall uses full-height bricks.
    put('3036','black',-10,0,-10,90)
    for x in (-40,20):
        put('3622','dark bluish grey',x,-24,60)
    for x in (-60,40):
        put('32000','dark bluish grey',x,-24,30,90)
        put('4070','tan',x,-24,-20)
    for x in (-50,30):
        put('3065','trans clear',x,-24,0)
    for x in (-40,20):
        put('3005','trans clear',x,-24,-20)
    put('3666','light bluish grey',-10,-8,-60)
    for x in (-60,40):
        put('3710','dark blue',x,-32,10,90)
    put('3666','dark blue',-10,-32,60)

    # Projecting white entrance canopy.
    put('3020','light bluish grey',-10,-32,-30)
    put('3710','white',-10,-40,-40)
    put('2431','light bluish grey',-10,-48,-40)

    # Continuous masonry band; a large plate floor replaces small trim stacks.
    for x in (-60,40):
        for z in (10,50):
            put('98283','dark tan',x,-56,z,90 if x==-60 else -90)
        put('4070','tan',x,-56,-20)
    for x in (-30,10):
        put('98283','dark tan',x,-56,60)
    for x in (-40,20):
        put('3065','trans clear',x,-56,-10,90)
    for x in (-50,-10,30):
        put('3020','light bluish grey',x,-64,30,90)
    for x in (-50,30):
        put('3023b','dark tan',x,-64,-20)

    # Upper story, glazed sides and the stepped navy roof.
    for x in (-50,-10,30):
        put('98283','dark tan',x,-88,40)
    for x in (-50,30):
        put('98283','dark tan',x,-88,-20,180)
    for x in (-60,40):
        put('3065','trans clear',x,-88,10,90)
    put('3004','medium blue',-10,-88,0)
    for x in (-50,30):
        put('87079','dark blue',x,-96,10,90)
    put('3068b','dark blue',-10,-96,30)

    # A stud-connected vertical sign, with four yellow lamps and a curved crown.
    put('3023b','dark tan',-10,-40,-20)
    put('3794b','medium blue',-10,-48,-20)
    lower = put('87087','white',-10,-72,-20)
    vertical = Pose((0,0,1, 1,0,0, 0,1,0))
    sign = m.attach('3710', color='white', to=lower.open[0], by=('hole',3), orient=vertical)
    for stud in sign.stud:
        m.attach('6141', color='trans yellow', to=stud, by=('tube',0), orient=vertical)
    put('3004','medium blue',-10,-112,0)
    put('3023b','light bluish grey',-10,-120,0)
    put('3794b','medium blue',-10,-128,0)
    put('6091','white',-10,-144,0)
    put('3070b','white',-10,-144,0)

    for x in (-50,-10,30):
        put('2412b','white',x,-72,60)
    for x in (-50,30):
        put('3023b','green',x,-8,-80)

    # Red carpet and paired planters identify the miniature theater entrance.
    for x in (-20,0):
        put('3069b','red',x,-8,-30,90)
    for x in (-40,20):
        pot = put('6141','dark purple',x,-8,-40)
        m.attach('33291', color='bright green', to=pot.stud[0], by=('tube',0), orient=spin(UP,45))
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
