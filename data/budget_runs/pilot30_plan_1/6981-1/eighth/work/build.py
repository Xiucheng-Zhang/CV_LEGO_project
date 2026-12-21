from brickagent import Assembly, ID, UP, move, spin, connectors, compatible


def build():
    """Return a connected 29-piece reduction using only the original inventory."""
    model = Assembly('Aerial Intruder reduced')
    placed = []

    def put(stem, xyz, color='black', rot=ID):
        pose = move(*xyz) @ rot
        # Find an exact seated stud connection for the specified design position.
        for source_type, target_types in [('hole', ('stud','open')), ('stud', ('hole',)), ('open', ('hole',))]:
            for source in connectors(stem, source_type):
                point = pose(source.at)
                for old in placed:
                    for target_type in target_types:
                        for target in getattr(old, target_type):
                            if sum((a-b)**2 for a,b in zip(point,target.at)) < 1e-6 and compatible(source,target):
                                try:
                                    obj = model.attach(stem, to=target, by=(source_type,source.index), orient=rot, color=color)
                                except ValueError:
                                    continue
                                placed.append(obj)
                                return obj
        obj=model.add(stem, pose=pose, color=color)
        placed.append(obj)
        return obj

    base=put('3036',(0,0,0))
    for x in (-30,30):
        put('2465',(x,-24,-120),rot=spin(UP,90))
    put('3029',(0,-32,-140),rot=spin(UP,90))
    left=put('3933',(-140,-8,-40),rot=spin(UP,-90))
    right=put('3934',(140,-8,-40),rot=spin(UP,90))

    # Rear window also supports the articulated cockpit roof.
    put('3020',(0,-32,40))
    rear=put('2443',(0,-104,50),rot=spin(UP,180))
    window=model.attach('2418a',to=rear.hinge[4],by=('hinge',0),orient=spin((1,0,0),-90)@spin(UP,180),color='trans neon green')
    placed.append(window)
    hinge=put('4275b',(-10,-112,40),rot=spin(UP,-90))
    flap=model.attach('4276b',to=hinge.hinge[0],by=('hinge',0),orient=spin((1,0,0),-35)@spin(UP,90),color='black')
    placed.append(flap)
    canopy=model.attach('2408p01',to=flap.open[0],by=('hole',7),orient=spin((1,0,0),-35),color='trans neon green')
    placed.append(canopy)

    for side in (-1,1):
        x=side*180
        block=put('2434',(x,-56,-20),rot=spin(UP,90))
        trim=model.attach('3795',to=block.open[8 if side==1 else 9],by=('hole',10),orient=spin((0,0,1),side*90)@spin(UP,90),color='white')
        placed.append(trim)
        pod=model.attach('2418a',to=trim.hole[1 if side==1 else 0],by=('stud',2 if side==1 else 0),orient=spin((0,0,1),side*90),color='trans neon green')
        placed.append(pod)
        boom=model.attach('4476',to=block.open[14 if side==1 else 15],by=('hole',0),orient=spin((0,0,1),side*90),color='black')
        placed.append(boom)
        engine=model.attach('4591',to=boom.open[0],by=('hole',0),orient=spin((0,0,1),side*90),color='white')
        placed.append(engine)

    for wing, side in ((left,-1),(right,1)):
        clip=model.attach('6019',to=wing.stud.near((side*210,-8,-10)),by=('hole',0),orient=spin(UP,side*90),color='black')
        model.attach('2569',to=clip.clip[0],by=('bar',0),orient=spin((1,0,0),90),color='trans neon green')

    pedestal=model.attach('3004',to=rear.open[0],by=('hole',0),orient=ID,color='white')
    turret=model.attach('3004',to=pedestal.stud[0],by=('hole',0),orient=ID,color='white')
    model.attach('4285a',to=turret.stud[0],by=('hole',2),orient=ID,color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
