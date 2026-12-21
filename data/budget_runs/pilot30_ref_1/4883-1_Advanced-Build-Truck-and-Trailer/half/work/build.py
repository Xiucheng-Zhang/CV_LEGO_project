from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    model = Assembly('Simplified truck and trailer')
    def put(part, color, x, y, z, turn=0, rot=None):
        pose = Pose(rot=tuple(rot), t=(x,y,z)) if rot is not None else move(x,y,z) @ spin(UP, turn)
        return model.add(part, color=color, pose=pose)

    # A continuous spine replaces the many overlapping small chassis plates.
    put('3029', 'black', 0,-40,60,90)
    put('3460', 'red', -10,-48,220,90)
    put('3460', 'red', 10,-48,220,90)
    put('3035', 'black', 0,-40,360,90)
    put('3032', 'dark bluish grey',0,-32,460,90)
    put('3032', 'dark bluish grey',0,-32,580,90)
    put('3020','red',0,-40,520,90)
    # Axles and wheels retain the original six-axle silhouette.
    for z, y, tire in [(-40,-24,'30648'),(80,-32,'30391'),(160,-32,'30391'),
                       (440,-24,'30648'),(520,-24,'30648'),(600,-24,'30648')]:
        axle=put('6249','dark bluish grey',0,y,z)
        if z == -40:
            put('3020','red',0,-32,z)
        for sign, pin in [(-1,0),(1,1)]:
            rim=model.attach('51377',to=axle.pin[pin],by=('socket',0),orient=spin(UP,-90 if sign<0 else 90),color='metallic silver',slide=-2 if sign<0 else 2)
            model.attach(tire,to=rim.fixed[0],by=('fixed',0),orient=spin(UP,-90 if sign<0 else 90),color='rubber black')

    # Broad cab floor and red bodywork.
    put('3020','red',0,-48,-40)
    put('3020','red',0,-48,20)
    put('3003','red',0,-72,20)
    put('6215','red',40,-72,20)
    put('6215','red',-40,-72,20,180)
    put('3010','red',0,-72,-50)
    for x in [-50,50]:
        put('3004','red',x,-72,-40,90)
        for y in [-96,-120]:
            put('3010','red',x,y,0,90)
            put('4070','red',x,y,-50)
            put('6141','trans clear',x,y+10,-64,rot=(1,0,0,0,0,-1,0,1,0))
    put('2436a','red',0,-80,-50)
    put('45677','red',0,-70,-80,rot=(1,0,0,0,0,-1,0,1,0))
    put('3010','red',0,-104,-50)
    put('3710','red',0,-112,-50)
    put('2436a','red',0,-120,-50)
    for x in [-20,20]:
        put('2412b','metallic silver',x,-110,-72,rot=(1,0,0,0,0,-1,0,1,0))
    # Windscreen, side glass and sloping roof.
    put('4176','trans brown',0,-168,-30)
    for x in [-50,50]:
        put('4864a','trans brown',x,-168,20,90 if x>0 else -90)
        put('3005','red',x,-144,-10)
        put('4070','red',x,-168,-10,90 if x>0 else -90)
    put('3032','red',0,-176,0)
    put('43710','red',30,-200,30)
    put('43711','red',-30,-200,30)
    put('3039','red',0,-200,-10)
    put('2436a','red',0,-184,30,180)
    put('3032','red',0,-144,52,rot=(-1,0,0,0,0,-1,0,-1,0))
    put('3003','red',0,-208,20)
    put('3023b','light bluish grey',0,-216,30)

    # Rear red bumper, attached to the last deck studs.
    put('2436a','red',0,-40,630,180)
    put('3666','red',0,-30,652,rot=(1,0,0,0,0,1,0,-1,0))

    # Trailer loading cradle: four original locking hinges form the uprights.
    put('3021','tan',-30,-48,340)
    put('3021','tan',30,-48,340)
    for sign in [-1,1]:
        for z in [310,370]:
            put('30383','black',sign*40,-48,z,0 if sign>0 else 180)
            put('44302a','tan',sign*52,-84,z,rot=(0,-sign,0,1,0,0,0,0,sign))
            put('3623','red',sign*60,-94,z,rot=(0,-sign,0,-1,0,0,0,0,-sign))
        put('3710','black',sign*52,-114,340,rot=(0,-sign,0,0,0,-1,sign,0,0))
        put('6636','red',sign*68,-114,340,rot=(0,-sign,0,0,0,1,-sign,0,0))
    put('45677','red',0,-64,310,180)
    return model


if __name__ == '__main__':
    from brickagent import check, parts, connections
    m=build()
    print('Parts:',len(parts(m)), 'Components:', len(connections(m).components))
    check(m)
    m.write('model.mpd')
