"""A reduced-piece six-axle red truck and low loader."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Red truck and trailer')
    cab_lift = 0
    def put(stem, color, x, y, z, rot=ID):
        return model.add(stem, color=color, pose=move(x, y - cab_lift, z) @ rot)
    turn = spin(UP, 90)
    back = spin(UP, 180)
    front_face = Pose((1,0,0, 0,0,-1, 0,1,0))
    back_face = Pose((-1,0,0, 0,0,-1, 0,-1,0))

    # One long chassis replaces the original stack of small supporting plates.
    put('3029', 'black', 0,-40,60,turn)
    bumper = put('2436a', 'red', 0,-32,-50)
    put('3023b', 'light bluish grey', 0,-32,-30)
    model.attach('45677', to=bumper.open[0], by=('hole',2),
                 orient=front_face, color='red')
    for z, y, tyre in [(-40,-24,'30648'), (80,-32,'30391'),
                        (160,-32,'30391'), (440,-24,'30648'),
                        (520,-24,'30648'), (600,-24,'30648')]:
        axle = put('6249', 'dark bluish grey',0,y,z)
        for side, pin in [(-1,0),(1,1)]:
            wheel = model.attach('51377', to=axle.pin[pin], by=('socket',0),
                                 orient=spin(UP, side*90), color='metallic silver')
            model.attach(tyre, to=wheel.fixed[0], by=('fixed',0),
                         orient=spin(UP, side*90), color='rubber black')

    # Broad cab floor, curved lower corners, and a hollow brick-built cab.
    put('3795','black',0,-48,0)
    cab_lift = 8
    put('3032','red',0,-48,0)
    put('3003','red',0,-72,20)
    put('6215','red',40,-72,20)
    put('6215','red',-40,-72,20,back)
    put('2357','black',30,-72,-50,turn)
    put('2357','black',-30,-72,-50)
    for x in [-50,50]:
        put('3010','red',x,-96,0,turn)
        put('4070','red',x,-96,-50)
        put('4070','red',x,-120,-50)
        put('3004','red',x,-120,-20,turn)
    put('3010','red',0,-96,-50)
    put('3010','red',0,-96,30)
    put('2357','red',-50,-120,30,spin(UP,-90))
    put('2357','red',50,-120,30,back)
    # Two small spacers position the grille bracket at the windscreen sill.
    put('3023b','light bluish grey',0,-104,-50)
    put('3023b','light bluish grey',0,-112,-50)
    grille = put('2436a','red',0,-120,-50)
    for x in [-20,20]:
        put('2412b','metallic silver',x,-110,-72,front_face)
    for x in [-50,50]:
        for y in [-86,-110]:
            put('6141','trans clear',x,y,-64,front_face)

    for x in [-50,50]:
        put('3005','red',x,-144,-10)
        post = put('4070','red',x,-168,-10,spin(UP,90 if x>0 else -90))
        model.attach('6141',to=post.open[0],by=('tube',0),color='trans neon orange')
        put('4864a','trans brown',x,-168,20,spin(UP,-90 if x>0 else 90))
    put('4176','trans brown',0,-168,-30)
    # The back panel needs only one bracket; the side windows brace the roof.
    put('2436a','red',0,-104,30,back)
    put('3032','red',0,-124,52,back_face)
    put('3032','red',0,-176,0)
    put('43710','red',30,-200,30)
    put('43711','red',-30,-200,30)
    put('3003','red',0,-200,20)
    put('3039','red',0,-200,-10)
    put('3023b','light bluish grey',0,-208,30)
    cab_lift = 0

    # A rigid, narrow drawbar joins both vehicles into one connected model.
    put('3020','red',0,-48,140)
    put('2445','black',0,-56,240,turn)
    put('3035','black',0,-48,340,turn)
    put('3020','red',0,-40,400)
    for z in [460,580]:
        put('3032','dark bluish grey',0,-32,z,turn)

    # Retain the recognizable tan uprights and red rails with fewer layers.
    for side in [-1,1]:
        for z in [310,370]:
            base = put('30383','black',side*40,-56,z,ID if side>0 else back)
            upright_rot = Pose((0,-side,0, 1,0,0, 0,0,side))
            model.attach('44302a',to=base.hinge[0],by=('hinge',0),
                         orient=upright_rot,color='tan')
        rail_rot = Pose((0,-side,0, 0,0,1, -side,0,0))
        put('6636','red',side*60,-102,340,rail_rot)

    put('45677','red',0,-72,310,back)

    # Simple rear lighting board.
    tail = put('2436a','red',0,-40,630,back)
    put('3020','red',0,-20,652,back_face)
    put('2412b','metallic silver',0,-30,660,back_face)
    for x in [-30,30]:
        put('3024','trans red',x,-30,660,back_face)
    return model


if __name__ == '__main__':
    from brickagent import check, parts, connections
    model = build()
    print('Pieces:',len(parts(model)))
    print('Components:',len(connections(model).components))
    check(model)
    model.write('model.mpd')
