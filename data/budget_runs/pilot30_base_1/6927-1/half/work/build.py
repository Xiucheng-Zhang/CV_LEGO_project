"""A simplified six-wheel planetary communications rover."""
from brickagent import Assembly, Pose

I = (1,0,0, 0,1,0, 0,0,1)
R = (0,0,1, 0,1,0, -1,0,0)
L = (0,0,-1, 0,1,0, 1,0,0)
B = (-1,0,0, 0,1,0, 0,0,-1)

def build():
    model = Assembly('Reduced all-terrain communications rover')
    def put(part, color, x, y, z, rot=I):
        return model.add(part, color=color, pose=Pose(rot=rot, t=(x,y,z)))

    # The two long beams carry all six original wheels.
    put('3035', 0, 0,0,0)
    for s in (-1,1):
        put('3895',0,70*s,-24,80,L)
        for z in (0,80,160):
            put('3749',7,80*s,-14,z,B if s<0 else I)
            put('3482',7,90*s,-14,z,R if s<0 else L)
            put('3483',256,90*s,-14,z,R if s<0 else L)
    put('3034',15,0,-32,100)
    put('3036',1,0,-40,160,L)

    # Stepped transparent cockpit and its white perimeter.
    put('4228',33,0,-48,-30)
    for s in (-1,1):
        put('3622',15,50*s,-24,10,R)
        put('3046',15,50*s,-48,10,R if s<0 else I)
        put('3710',15,50*s,-56,-40,L)
        put('3010',33,50*s,-80,-20,R)
        put('3010',15,70*s,-56,60,R)
        put('3622',15,70*s,-48,150,R)
        put('3957a',0,70*s,-64,70)
    put('3666',15,0,-56,-110)
    put('3939',33,0,-80,-70)
    put('3939',33,0,-104,-30)
    put('3829c01',7,0,-16,-30)

    # Cabin: retain the three large windows and printed blue panels.
    for s in (-1,1):
        put('3009',1,50*s,-64,140,R)
        put('3039p23',1,20*s,-64,90,B)
        put('3004',1,30*s,-64,220,R)
        put('3660b',1,30*s,-88,220,R if s<0 else L)
        put('3039p34',1,50*s,-112,220,L if s<0 else R)
        put('3004p20',1,50*s,-136,220,R if s<0 else L)
        put('3005',1,50*s,-88,90,L)
        put('3004',1,50*s,-112,100,R)
        put('3004p90',1,50*s,-136,100,R if s<0 else L)
        put('4033',1,50*s,-136,160,R if s<0 else L)
        put('3855b',46,54*s,-102,160,R if s<0 else L)
    put('4033',1,0,-136,90)
    put('3855b',46,0,-102,86)
    put('3036',46,0,-144,160,R)

    # Radar array, lowered with the simplified roof.
    for z in (110,210):
        put('4070',7,-10,-168,z,R)
        put('3710',7,-24,-188,z,(0,1,0, 1,0,0, 0,0,-1))
        put('3960',7,-8,-218,z,(0,1,0, 0,0,-1, -1,0,0))
        put('3062b',34,8,-218,z,(0,1,0, 0,0,-1, -1,0,0))
    put('3666',7,-16,-218,160,(0,1,0, 0,0,-1, -1,0,0))

    # Rear thrusters attach directly to the cabin floor.
    for s in (-1,1):
        put('3023b',15,50*s,-48,220,R)
        put('3956',15,60*s,-28,240,(-1,0,0, 0,0,1, 0,1,0))
        put('3943b',0,60*s,-28,248,(0,0,1, 1,0,0, 0,1,0))
    return model

if __name__ == '__main__':
    from brickagent import check
    check(build())
