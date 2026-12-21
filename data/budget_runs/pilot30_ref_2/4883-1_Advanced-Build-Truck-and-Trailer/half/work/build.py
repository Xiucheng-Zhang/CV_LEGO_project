"""A reduced-piece, six-axle red truck and low trailer."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    model = Assembly('Truck and trailer')
    def add(part, color, x, y, z, rot=None):
        return model.add(part, color=color, pose=move(x,y,z) @ (rot or ID))
    rz = spin(UP, 90)
    opposite = spin(UP, 180)
    front = Pose(rot=(1,0,0, 0,0,-1, 0,1,0))
    back = Pose(rot=(-1,0,0, 0,0,-1, 0,-1,0))

    # Six original axles and all twelve wheels preserve the running gear.
    for z, y, tyre in [(-40,-24,'30648'), (80,-32,'30391'), (160,-32,'30391'),
                        (440,-24,'30648'), (520,-24,'30648'), (600,-24,'30648')]:
        axle = add('6249','dark bluish grey',0,y,z)
        for side in (-1,1):
            rotation = spin(UP, 90*side)
            rim = model.attach('51377',color='metallic silver',
                               to=axle.pin[0 if side == -1 else 1], by=('socket',0),
                               orient=rotation)
            model.attach(tyre,color='rubber black',to=rim.fixed[0],by=('fixed',0),orient=rotation)

    # Large plates replace the layered chassis and form a rigid towing spine.
    add('3020','red',0,-32,-40)
    add('3029','black',0,-40,60,rz)
    add('3032','red',0,-56,-20)
    add('3020','red',0,-48,-20,rz)
    for z in (460,580):
        add('3032','dark bluish grey',0,-32,z,rz)
    add('3795','black',0,-40,520,rz)
    add('3035','black',0,-40,340,rz)
    add('2445','black',0,-48,280,rz)

    # Lift the cab one plate above the chassis for tyre clearance.
    def cab(part, color, x, y, z, rot=None):
        return add(part, color, x, y-8, z, rot)
    cab('6215','red',40,-72,20)
    cab('6215','red',-40,-72,20,opposite)
    cab('2357','black',30,-72,-50,rz)
    cab('2357','black',-30,-72,-50)
    for x in (-50,50):
        cab('3010','red',x,-96,0,rz)
        cab('4070','red',x,-96,-50)
        cab('4070','red',x,-120,-50)
        cab('3004','red',x,-120,-20,rz)
        cab('3005','red',x,-144,-10)
        cab('4070','red',x,-168,-10,spin(UP,90 if x > 0 else -90))
        cab('4864a','trans brown',x,-168,20,spin(UP,-90 if x > 0 else 90))
    cab('3010','red',0,-104,-50)
    cab('3710','red',0,-120,-50)
    cab('2357','red',-50,-120,30,spin(UP,-90))
    cab('2357','red',50,-120,30,opposite)
    cab('4176','trans brown',0,-168,-30)
    cab('3032','red',0,-176,0)
    cab('43710','red',30,-200,30)
    cab('43711','red',-30,-200,30)
    cab('3003','red',0,-200,20)
    cab('3039','red',0,-200,-10)
    cab('3023b','light bluish grey',0,-208,30)

    # The back wall hangs from the roof bracket, avoiding an internal stack.
    # Preserve the grille, round lamps and deep curved front bumper.
    cab('2436a','red',0,-168,30,opposite)
    cab('3032','red',0,-128,52,back)
    cab('2436a','red',0,-112,-50)
    for x in (-20,20):
        cab('2412b','metallic silver',x,-102,-72,front)
    for x in (-50,50):
        for y in (-86,-110):
            cab('6141','trans clear',x,y,-64,front)
    cab('2436a','red',0,-80,-50)
    cab('45677','red',0,-70,-80,front)

    for side in (-1,1):
        r = Pose(rot=(0,-side,0, side,0,0, 0,0,1))
        cab('6091','red',side*88,-158,10,r)
        cab('6141','trans neon orange',side*88,-158,10,r)

    # The trailer's two upright side rails retain its open frame silhouette.
    for side in (-1,1):
        for z in (310,370):
            add('30383','black',side*40,-48,z,ID if side == 1 else opposite)
            r = Pose(rot=(0,-side,0, 1,0,0, 0,0,side))
            add('44302a','tan',side*52,-84,z,r)
        r = Pose(rot=(0,-side,0, 0,0,1, -side,0,0))
        add('6636','red',side*60,-94,340,r)
    add('45677','red',0,-64,310,opposite)
    # Raised coupling and the wide red rear bumper with tail lamps.
    add('3010','red',10,-72,240,rz)
    add('2431','light bluish grey',10,-80,240,rz)
    add('2436a','red',0,-40,630,opposite)
    rear = Pose(rot=(1,0,0, 0,0,1, 0,-1,0))
    add('3666','red',0,-30,652,rear)
    for x in (-40,40):
        add('3023b','trans red',x,-30,660,rear)
    add('2412b','metallic silver',0,-30,660,rear)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
