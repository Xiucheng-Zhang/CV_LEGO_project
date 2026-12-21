"""A 48-piece Island Hopper retaining its twin props and boat hull."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Island Hopper simplified')
    def put(part, color, x, y, z, yaw=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,yaw))

    # Boat hull: broad black keel, white waterline, and pointed red bow.
    put('3032','black',0,-32,0)
    for s in (-1,1):
        put('2626','white',0,-24,s*140,180 if s==1 else 0)
        put('3008','white',s*50,-24,0,90)
        put('50303','black',0,0,s*110,180 if s==1 else 0)
        put('50303','black',0,-32,s*130,180 if s==1 else 0)
    put('3002','red',0,-56,-110,90)
    for s,part in ((-1,'6564'),(1,'6565')):
        put(part,'red',s*40,-56,-110)
        put(part,'red',s*20,-56,-170)
    put('2437','trans brown',0,-88,-90)

    # Tall cabin sides support the broad wing roots and the aft roof.
    for s in (-1,1):
        for z in (-20,100):
            put('2377','red',s*50,-80,z,90)
        put('3032','light grey',s*80,-88,0)
    put('3031','light grey',0,-96,0)
    put('32083','light grey',0,-104,80,90)

    # The engine bricks also tie each outer wing to its root plate.
    for s,wing in ((-1,'30355'),(1,'30356')):
        put(wing,'light grey',s*260,-88,0, -90 if s==-1 else 90)
        engine = put('2458','dark grey',s*140,-112,-50)
        put('3004','red',s*140,-112,10)
        put('3795','red',s*140,-120,0,90)
        model.attach('30332',to=engine.pin[0],by=('socket',0),orient=spin((0,0,1),-120),color='brown')

        # A narrow float beneath each engine, tied to the wing by a panel.
        put('3003','white',s*160,-24,0)
        put('3795','red',s*160,-32,0,90)
        put('4864ap01','black',s*150,-80,0,90)

    # Two rising wedges form a light tail boom; wings and fin close the top.
    put('4856','red',0,-56,210)
    put('4856','red',0,-80,290)
    for s in (-1,1):
        put('2413','light grey',s*90,-88,320, -90 if s==-1 else 90)
    put('3037','light grey',0,-80,190)
    put('3037','light grey',0,-104,270)
    put('2412b','brown',0,-104,10)
    put('4213','light grey',0,-104,-40,180)
    put('6239','black',0,-96,310)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
