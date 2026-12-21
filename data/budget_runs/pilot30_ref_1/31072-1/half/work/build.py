"""A simplified Extreme Engines racer, using the original inventory."""
from math import cos, sin, radians
from brickagent import Assembly, Pose, ID


def build():
    model = Assembly('Reduced Extreme Engines')
    c, s = cos(radians(15)), sin(radians(15))
    def add(part, color, xyz, rot=None):
        return model.add(part, color=color, pose=Pose(rot or ID.rot, xyz))
    ry = (0,0,1, 0,1,0, -1,0,0)
    ryn = (0,0,-1, 0,1,0, 1,0,0)
    back = (-1,0,0, 0,1,0, 0,0,-1)
    # The single long chassis plate ties the two axles and body together.
    add('4282',71,(0,0,0),ry)
    add('3700',72,(10,-24,-80),ryn)
    add('3701',72,(10,-24,140),ry)
    for z in (-80,160):
        add('44294',71,(0,-14,z))
        for x,r in ((60,ryn),(-60,ry)):
            add('55982',15,(x,-14,z),r)
            add('89201',256,(x,-14,z),r)
    # Low front wing and the original continuous white tapered nose.
    add('3666',191,(0,-8,-130))
    add('43723',191,(-30,-8,-160),ry)
    add('43722',191,(30,-8,-160),ryn)
    nosebase=add('11215',15,(0,-32,-50),back)
    add('93589',15,(0,-40,-120))
    cockpit=add('30350b',15,(0,-40,-50))
    for x,r,p in ((-40,ryn,'24299'),(40,ry,'24307')):
        add(p,321,(x,-24,-140),r)
    add('99780',15,(50,-16,-140),ryn)
    add('99780',15,(-50,-16,-140),ry)
    add('85984',321,(64,-18,-140),(0,-1,0, 0,0,1, -1,0,0))
    add('85984',321,(-64,-18,-140),(0,1,0, 0,0,1, 1,0,0))
    # Steering column is clipped into the cockpit cover.
    column=model.attach('4697b',to=cockpit.clip[0],by=('bar',1),
        orient=Pose((0,0,-1, -c,-s,0, -s,c,0)),color=71,slide=1.499)
    model.attach('30663',to=column.bar[2],by=('clip',0),color=0,slide=-5.25,
        orient=Pose((1,0,0, 0,s,c, 0,-c,s)))
    # Rear cradle supports engine and two broad, simplified side pods.
    add('11215',15,(0,-32,90))
    add('3020',0,(0,-16,20),ry)
    for sign in (-1,1):
        bracketrot=ry if sign<0 else ryn
        add('44728',0,(10*sign,-40,80),bracketrot)
        side=(0,-sign,0, 0,0,sign, -1,0,0)
        curve=(0,-sign,0, -sign,0,0, 0,0,-1)
        add('3795',191,(32*sign,-20,60),side)
        for y in (-10,-30):
            add('61678',321,(56*sign,y,80),curve)
        grille=(0,-sign,0, -sign,0,0, 0,0,-1)
        add('2877',15,(56*sign,-20,30),grille)
        add('32028',71,(10*sign,-48,100),ryn if sign>0 else ry)
    add('50943',179,(0,-80,100))
    add('47759',15,(0,-56,130),back)
    add('85984',15,(0,-40,70))
    # Tall rear wing preserves the original white, orange and blue profile.
    add('3023b',15,(0.0, -32.0, 150.0),(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    add('48336',15,(0.0, -40.0, 150.0),(-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0))
    add('99206',15,(-30.0, -68.0, 176.0),(0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('99206',15,(30.0, -68.0, 176.0),(0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('92280',15,(-10.0, -48.0, 176.0),(0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('3710',15,(0.0, -78.0, 168.0),(-1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.0, 0.0))
    add('15068',15,(0.0, -68.0, 176.0),(1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('11477',191,(-30.0, -68.0, 176.0),(1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('11477',191,(30.0, -68.0, 176.0),(1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('24299',321,(-48.0, -68.0, 172.0),(0.0, 1.0, 0.0, 0.0, 0.0, -1.0, -1.0, 0.0, 0.0))
    add('24307',321,(48.0, -68.0, 172.0),(0.0, -1.0, 0.0, 0.0, 0.0, -1.0, 1.0, 0.0, 0.0))
    return model


if __name__ == '__main__':
    from brickagent import check
    result = build()
    check(result)
    result.write('model.mpd')
