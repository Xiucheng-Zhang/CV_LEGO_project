from brickagent import Assembly, Pose, ID, move, spin, UP


def build():
    m = Assembly('Reduced truck and trailer')
    def put(p, c, x, y, z, rot=None):
        return m.add(p, color=c, pose=move(x,y,z) @ (rot or ID))
    turn = spin(UP,90)
    back = spin(UP,180)
    front = spin((1,0,0),90)
    # The six original axles and twelve silver wheels.
    for z,y,tyre in [(-40,-24,'30648'),(80,-32,'30391'),(160,-32,'30391'),(440,-24,'30648'),(520,-24,'30648'),(600,-24,'30648')]:
        put('6249',72,0,y,z)
        for x in [-60,60]:
            r = spin(UP,90 if x>0 else -90)
            put('51377',80,x,y+10,z,r)
            put(tyre,256,x,y+10,z,r)
    # Continuous, overlapping plate spine.
    put('3020',4,0,-32,-40)
    put('3029',0,0,-40,60,turn)
    put('3032',72,0,-32,460,turn)
    put('3032',72,0,-32,580,turn)
    put('3035',0,0,-40,520,turn)
    put('2445',0,0,-40,320,turn)
    put('3020',4,0,-48,180,turn)
    # Cab floor on two solid pillars.
    put('3003',4,0,-64,0)
    put('3010',4,0,-64,30)
    put('3032',4,0,-72,-20)
    put('3020',4,0,-72,40)
    for x in [-50,50]:
        put('3010',4,x,-96,0,turn)
        for y in [-96,-120]:
            put('4070',4,x,y,-50)
            put('6141',47,x,y+10,-64,front)
        put('3004',4,x,-120,-20,turn)
        put('3005',4,x,-144,-10)
        put('4070',4,x,-168,-10,spin(UP,90 if x>0 else -90))
        put('4864a',40,x,-168,20,spin(UP,-90 if x>0 else 90))
    put('3010',4,0,-96,30)
    put('2357',4,-50,-120,30,spin(UP,-90))
    put('2357',4,50,-120,30,back)
    put('3010',4,0,-104,-50)
    put('3710',4,0,-112,-50)
    put('2436a',4,0,-120,-50)
    # Silver grille and red curved bumper.
    for x in [-20,20]:
        put('2412b',80,x,-110,-72,front)
    put('2436a',4,0,-80,-50)
    put('45677',4,0,-70,-80,front)
    put('4176',40,0,-168,-30)
    put('3032',4,0,-176,0)
    put('43710',4,30,-200,30)
    put('43711',4,-30,-200,30)
    put('3039',4,0,-200,-10)
    put('3003',4,0,-200,20)
    put('3023b',71,0,-208,30)
    # Trailer load cradle with the original tan upright hinges.
    put('3021',19,-20,-48,330,turn)
    put('3021',19,20,-48,330,turn)
    for s in [-1,1]:
        r = ID if s>0 else back
        for z in [310,350]:
            put('30383',0,s*40,-56,z,r)
            put('44302a',19,s*52,-92,z,Pose((0,-s,0,1,0,0,0,0,s)))
            put('3623',4,s*60,-102,z,Pose((0,-s,0,-1,0,0,0,0,-s)))
        put('3710',0,s*52,-122,340,Pose((0,-s,0,0,0,-1,s,0,0)))
        put('6636',4,s*68,-122,340,Pose((0,-s,0,0,0,1,-s,0,0)))
    # Rear cab panel and trailer lamps.
    put('2357',0,10,-120,30,back)
    put('2436a',4,0,-128,30,back)
    put('3032',4,0,-148,52,Pose((-1,0,0,0,0,-1,0,-1,0)))
    put('2436a',4,0,-40,630,back)
    put('2412b',80,0,-30,652,spin((1,0,0),-90))
    for x in [-30,30]:
        put('6141',38,x,-30,652,spin((1,0,0),-90))
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
