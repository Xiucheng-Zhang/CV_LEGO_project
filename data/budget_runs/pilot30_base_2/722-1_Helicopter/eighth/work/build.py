from brickagent import Assembly, ID, move, spin


def build():
    model = Assembly('Compact red helicopter')
    across = spin((0, 1, 0), 90)

    # Two long runners and two transverse landing-gear supports.
    left = model.add('3008', pose=move(0, 32, -30), color='red')
    right = model.add('3008', pose=move(0, 32, 30), color='red')
    supports = []
    for x in (-30, 30):
        supports.append(model.attach('3010', to=left.stud.near((x,32,-30)),
                                     by=('hole',3), orient=across, color='light grey'))
    floor = model.attach('3795', to=supports[0].stud.near((-30,8,-10)),
                         by=('hole',2), orient=ID, color='red')

    # A tall transparent nose and a compact red engine compartment.
    model.attach('3678a', to=floor.stud.near((-50,0,10)),
                 by=('hole',0), orient=across, color='trans clear')
    body = model.attach('3003', to=floor.stud.near((-10,0,-10)),
                        by=('hole',0), orient=ID, color='red')
    model.attach('3039', to=floor.stud.near((50,0,-10)),
                 by=('hole',0), orient=spin((0,1,0),-90), color='red')
    mast = model.attach('3004', to=body.stud.near((-10,-24,10)),
                        by=('hole',0), orient=across, color='red')
    tail = model.attach('3008', to=body.stud.near((10,-24,10)),
                        by=('hole',0), orient=ID, color='red')
    fin = model.attach('3298', to=tail.stud[5], by=('hole',0),
                       orient=across, color='red')
    model.attach('3024', to=fin.stud[0], by=('hole',0),
                 orient=ID, color='trans yellow')

    # The yellow hub and opposing red blades retain the original rotor colors.
    hub = model.attach('3461', to=mast.stud[0], by=('hole',9),
                       orient=spin((0,1,0),-30), color='yellow')
    rotor_orientation = spin((0,1,0),-30)
    model.attach('3460', to=hub.stud[0], by=('hole',7),
                 orient=rotor_orientation, color='red')
    model.attach('3460', to=hub.stud[7], by=('hole',0),
                 orient=rotor_orientation, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
