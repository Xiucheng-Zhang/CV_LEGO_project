"""A compact twin-prop Island Hopper made from the original inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Island Hopper — reduced')
    def add(stem, color, x=0, y=0, z=0, turn=0):
        return model.add(stem, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # A molded bow and two long spars support the flying-boat fuselage.
    add('2626','white',z=-60)
    add('3008','white',x=-10,z=80,turn=90)
    add('3008','white',x=10,z=80,turn=90)
    add('3032','black',y=-8)
    add('6564','red',x=-20,y=-24,z=-90)
    add('6565','red',x=20,y=-24,z=-90)
    add('2437','trans brown',y=-56,z=-50)
    add('3031','light grey',y=-64,z=-20)
    add('32083','light grey',y=-32,z=60,turn=90)

    # Overlapping wing panels carry the red nacelles and twin propellers.
    for sign, tip in [(-1,'30355'),(1,'30356')]:
        add('3032','light grey',x=sign*60,y=-40,z=60,turn=90)
        add(tip,'light grey',x=sign*200,y=-48,z=60,turn=sign*90)
        add('3795','red',x=sign*140,y=-56,z=60,turn=90)
        engine=add('2458','dark grey',x=sign*140,y=-80,z=10)
        model.attach('30332',color='brown',to=engine.pin[0],by=('socket',0),
                     orient=spin((0,0,1),120))

    add('4856','red',y=-24,z=190)
    add('4857','light grey',y=-8,z=100,turn=90)
    add('2413','light grey',x=-90,y=-32,z=240,turn=-90)
    add('2413','light grey',x=90,y=-32,z=240,turn=90)
    add('6239','black',y=-40,z=230)
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
