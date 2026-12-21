from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    m = Assembly('Aerial Intruder — reduced')
    def put(part, xyz, color='black', rot=ID):
        return m.add(part, pose=move(*xyz) @ rot, color=color)
    rz = lambda a: spin((0, 0, 1), a)
    ry = lambda a: spin((0, 1, 0), a)
    rx = lambda a: spin((1, 0, 0), a)

    # A broad rear deck and two single-piece structural spars.
    deck = put('3029', (0, 0, 0))
    for z in [-30, 30]:
        put('2465', (0, -24, z))

    # Four original octagonal windows form the two flanking pods.
    for x in [-160, 160]:
        pod = put('2434', (x, -72, -60), rot=ry(90))
        for side in [-1, 1]:
            hrot = Pose(rot=(0,-side,0, -side,0,0, 0,0,-1))
            hinge = put('3937', (x + side*44, -52, -90), rot=hrot)
            crot = Pose(rot=(0,-side,0, side,0,0, 0,0,1))
            m.attach('2418a', to=hinge.hinge[0], by=('hinge',0), orient=crot,
                     color='trans neon green')
        rear = put('2434', (x,-72,20), rot=ry(90))
        side = 1 if x>0 else -1
        arot = rz(90*side)
        arm = put('4476', (x+side*140,-52,60), rot=arot)
        brot = Pose(rot=(0,0,-side, -side,0,0, 0,1,0))
        bracket = put('3956',(x+side*120,-52,80),rot=brot)
        put('4591',(x+side*120,-52,88),'white',brot)

    # The large printed canopy keeps its characteristic sloping silhouette.
    pedestal = put('3001',(0,-48,40))
    fixed = m.attach('4275b',to=pedestal.stud.near((10,-48,40)),
                     by=('hole',0),orient=ry(90),color='black')
    tilted = m.attach('4276b',to=fixed.hinge[0],by=('hinge',0),
                      orient=rx(-45) @ ry(-90),color='black')
    canopy = m.attach('2408p01',to=tilted.open[0],by=('hole',10),
                      orient=rx(-45),color='trans neon green')
    # Radar above the canopy, carried by its rear studded shelf.
    riser = m.attach('3004',to=canopy.stud[7],by=('hole',0),orient=rx(-45),color='white')
    mount = m.attach('4276b',to=riser.stud[0],by=('hole',0),
                     orient=rx(-45) @ ry(90),color='white')
    level = m.attach('4275b',to=mount.hinge[0],by=('hinge',0),
                     orient=ry(-90),color='black')
    m.attach('4285a',to=level.open[0],by=('hole',0),orient=ID,color='black')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
