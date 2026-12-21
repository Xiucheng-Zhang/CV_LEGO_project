"""Compact six-wheel Shell tanker, using only the donor model's parts."""
from brickagent import Assembly, Pose


def build():
    model = Assembly('Compact Shell tanker')
    def put(part, color, x, y, z, rotation=(1,0,0,0,1,0,0,0,1)):
        return model.add(part, color=color, pose=Pose(rot=rotation, t=(x,y,z)))
    quarter = (0,0,1,0,1,0,-1,0,0)
    opposite = (0,0,-1,0,1,0,1,0,0)
    reverse = (-1,0,0,0,1,0,0,0,-1)

    # Two overlapping longitudinal plates carry all three axles.
    put('3034', 'black', 70,-48,-20,quarter)
    put('3832', 'black', 70,-56,120,quarter)
    put('3020', 'black', 70,-48,180,quarter)
    for z in (-60,40,180):
        put('3020' if z != 180 else '3022','black',70,-40,z,quarter)
        put('122c01','black',70,-32,z)
        for x, orientation in ((40,quarter),(100,opposite)):
            put('4084','black',x,-26,z,orientation)

    # Original cab silhouette, printed doors, glass and opening roof.
    put('4211','red',70,-64,-60)
    put('3710','red',70,-64,-90)
    put('3829c01','white',70,-64,-70)
    put('3010','white',70,-88,-10)
    for x, door in ((40,'3821p60'),(100,'3822p60')):
        lamp = put('4070','white',x,-88,-90)
        model.attach('3024',to=lamp.open[0],by=('hole',0),color='trans yellow')
        put(door,'white',x,-88,-70)
    for y in (-72,-80):
        put('3023b','black',70,y,-90,reverse)
    put('4175','black',70,-88,-90)
    put('3823','trans clear',70,-136,-70)
    put('4213','white',70,-144,-40)
    put('4214','white',70,-136,-10)

    # Eight-stud tank: tapered yellow belly, continuous red stripe,
    # white walls and sloped shoulders with two black filling caps.
    for z in (60,100,140,180):
        put('3660b','yellow',60,-80,z,quarter)
        put('3660b','yellow',80,-80,z,opposite)
    for x in (40,100):
        put('3460','red',x,-88,120,quarter)
        put('3009','white',x,-112,140,quarter)
    put('3001','white',70,-112,60)
    put('3004','white',70,-112,190)
    for z in (80,160):
        put('3037','white',60,-136,z,quarter)
        put('3037','white',80,-136,z,opposite)
        put('4032a','black',70,-144,z,quarter)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
