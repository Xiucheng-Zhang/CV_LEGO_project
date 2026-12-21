from brickagent import Assembly, Pose, move, spin, UP, parts, connections, check


def build():
    model = Assembly('Formula 1 - reduced')
    def put(stem, color, x, y, z, rot=0):
        p = move(x,y,z) @ spin(UP, rot) if isinstance(rot,(int,float)) else Pose(tuple(rot),(x,y,z))
        return model.add(stem, color=color, pose=p)
    # Long, overlapping chassis plates.
    put('3035',72,0,0,0,90)
    put('2445',72,0,-8,-100,90)
    put('3020',72,0,-8,100,90)
    put('3034',14,0,-16,40,90)
    for z,c in [(-150,72),(-130,72),(110,72),(130,320)]:
        put('3666',c,0,0,z)
    # Four original wheel mounts, rims and tyres.
    for x in [-50,50]:
        for z in [-140,120]:
            put('2458',71,x,-24,z,90 if x>0 else -90)
            put('55981',71,80 if x>0 else -80,-14,z,-90 if x>0 else 90)
            put('30648',256,80 if x>0 else -80,-14,z,-90 if x>0 else 90)
    put('3666',14,0,-32,-130)
    put('3795',14,0,-32,120)
    # Nose and front wing.
    put('3020',14,0,-16,-160,90)
    put('3298',14,0,-40,-170)
    put('3666',14,0,-16,-210)
    for x in [-50,50]:
        put('3023b',14,x,-8,-200,90)
        put('54200',14,x,-8,-190)
    # Low front cowling, with a wider dashboard.
    for x in [-10,10]:
        put('4070',14,x,-32,-110,90 if x>0 else -90)
    put('3010',14,0,-32,-50)
    put('3020',14,0,-40,-100,90)
    put('3021',14,0,-48,-70,90)
    for x in [-10,10]:
        put('54200',14,x,-48,-50)
    # Cockpit floor and side pontoons.
    put('3068b',320,0,-24,0)
    for x in [-30,30]:
        put('30414',72,x,-24,40,90 if x>0 else -90)
        put('3666',14,x,-32,20,90)
        put('2412b',71,x,-40,0,90)
        put('3004',0,10 if x>0 else -10,-40,60,90)
        put('3623',72,48 if x>0 else -48,-14,10,
            (0,-1,0,0,0,-1,1,0,0) if x>0 else (0,1,0,0,0,1,1,0,0))
        put('50950',72,64 if x>0 else -64,-14,50,
            (0,-1,0,-1,0,0,0,0,-1) if x>0 else (0,1,0,1,0,0,0,0,-1))
    # Rear engine cover.
    put('3021',14,0,-48,70,90)
    put('3794a',320,0,-24,30)
    put('54200',72,0,-24,30,180)
    for x in [-10,10]:
        put('50950',14,40 if x>0 else -40,-22,-90,
            (0,-1,0,1,0,0,0,0,1) if x>0 else (0,1,0,-1,0,0,0,0,1))
        put('54200',14,x,-56,50,180)
    put('41770',14,-20,-56,80,180)
    put('41769',14,20,-56,80,180)
    # A raised, inclined rear wing using the original clip mechanism.
    put('3022',0,0,-16,140)
    put('3023b',72,0,-24,150)
    handle=put('48336',0,0,-32,150,180)
    wing=Assembly('rear wing')
    clip=wing.add('6019',color=14,pose=move(-10,0,0))
    wing.add('6019',color=14,pose=move(10,0,0))
    wing.add('43723',color=14,pose=move(30,-8,10) @ spin(UP,90))
    wing.add('43722',color=14,pose=move(-30,-8,10) @ spin(UP,-90))
    wing.add('2431',color=14,pose=move(0,-16,0))
    model.attach(wing,to=handle.bar[0],by=clip.clip[0],orient=spin((1,0,0),44),slide=-10)
    return model


if __name__ == '__main__':
    model=build()
    print('Pieces:',len(parts(model)))
    print('Connected components:', len(connections(model).components))
    check(model)
    model.write('model.mpd')
