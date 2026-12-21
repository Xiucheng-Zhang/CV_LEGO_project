from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_ship')
    # Staggered seams connect the three continuous hull stripes.
    for x in (-100, -20, 60):
        model.add('3001', color='yellow', pose=move(x, 0, 0))
    model.add('3003', color='yellow', pose=move(120, 0, 0))
    for x in (-80, 0, 80):
        model.add('3001', color='blue', pose=move(x, 24, 0))
    for x in (-120, -40, 40, 120):
        model.add('3001', color='red', pose=move(x, -24, 0))

    # Bow, winch and yellow mast.
    bow = model.add('3001', color='blue', pose=move(-120, -48, 0))
    winch = model.attach('3137c05', to=bow.stud[4], by=('hole', 0),
                         orient=spin(UP, 90), color='black')
    # Align the mast with the winch's regular top stud grid.
    mast = model.attach('3004', to=winch.stud[0], by=('hole', 0),
                        orient=spin(UP, 90), color='yellow')
    for _ in range(2):
        mast = model.attach('3004', to=mast.stud[0], by=('hole', 0),
                            orient=spin(UP, 90), color='yellow')
    cross = model.attach('3010', to=mast.stud[0], by=('hole', 1),
                         orient=spin(UP, 90), color='yellow')
    for i in (0, 3):
        model.attach('3005', to=cross.stud[i], by=('hole', 0), color='red')
    top = model.attach('3004', to=cross.stud[1], by=('hole', 0),
                       orient=spin(UP, 90), color='yellow')
    model.attach('3004', to=top.stud[0], by=('hole', 0),
                 orient=spin(UP, 90), color='yellow')

    # White cabin, red wheelhouse and a transparent window band.
    cabin = model.add('3001', color='white', pose=move(100, -48, 0))
    cabin = model.attach('3001', to=cabin.stud[0], by=('hole', 0), orient=ID, color='white')
    sill = model.attach('3020', to=cabin.stud[0], by=('hole', 0), orient=ID, color='red')
    wall = model.attach('3002', to=sill.stud[0], by=('hole', 0), orient=ID, color='red')
    windows = []
    for i in (0, 4):
        windows.append(model.attach('3004', to=wall.stud[i], by=('hole', 0), orient=spin(UP, 90), color='trans clear'))
    model.attach('3020', to=windows[0].stud[0], by=('hole', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
