from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact repair truck')
    deck = model.add('3033', color='dark bluish grey', pose=spin(UP, 90))

    # Bare wheel rims retain four wheels within the strict part budget.
    for side in (-1, 1):
        orientation = ID if side == 1 else spin(UP, 180)
        for z in (-60, 60):
            mount = model.attach('4488', to=deck.hole.near((side * 30, 8, z - side * 10)),
                                 by=('stud', 0), orient=orientation, color='black')
            model.attach('6014a', to=mount.hinge[0], by=('hinge', 0), color='light bluish grey')

    windshield = model.attach('4176', to=deck.stud.near((-50, 0, -90)),
                              by=('hole', 0), orient=ID, color='trans brown')
    model.attach('52031', to=windshield.open[1], by=('hole', 7), orient=ID, color='yellow')
    boom = model.attach('30388', to=deck.stud.near((10, 0, 10)),
                        by=('hole', 0), orient=spin(UP, 90), color='light bluish grey')
    model.attach('51858', to=boom.hinge[0], by=('hinge', 0),
                 orient=spin(UP, 180), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
