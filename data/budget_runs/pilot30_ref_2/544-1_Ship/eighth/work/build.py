from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_ship')
    # Three keel bricks are tied together by the staggered red deck.
    for x in (-100, -20, 60):
        model.add('3001', color='yellow', pose=move(x, 0, 0))
    deck = model.add('3034', color='red', pose=move(-40, -8, 0))
    model.add('3020', color='red', pose=move(80, -8, 0))
    # Blue raised bow and a slender yellow mast.
    bow = model.attach('3002', to=deck.stud[0], by=('hole', 2), orient=ID, color='blue')
    machinery = model.add('3137c05', color='black',
                          pose=move(-120, -56, 0) @ spin(UP, 90))
    mast = model.attach('3004', to=machinery.stud[0], by=('hole', 0),
                        orient=spin(UP, 90), color='yellow')
    for _ in range(2):
        mast = model.attach('3004', to=mast.stud[0], by=('hole', 0),
                            orient=spin(UP, 90), color='yellow')
    # A compact white cabin, clear bridge windows, and a red roof.
    cabin = model.add('3001', color='white', pose=move(80, -32, 0))
    for z in (-10, 10):
        model.add('3004', color='trans clear', pose=move(80, -56, z))
    model.add('3001', color='red', pose=move(80, -80, 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
