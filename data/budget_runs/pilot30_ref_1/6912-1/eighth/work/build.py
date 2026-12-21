from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Super Soarer — 16 pieces')
    along = spin(UP, 90)
    # Long plates carry the fuselage and both wings.
    front = model.add('3034', color='black', pose=move(0, 0, 0) @ along)
    rear = model.add('3832', color='yellow', pose=move(0, -8, 160) @ along)
    for side in (-1, 1):
        model.add('3832', color='yellow', pose=move(side * 100, 0, 100))
        model.add('50304' if side == 1 else '50305', color='yellow',
                  pose=move(side * 120, -8, 70) @ spin(UP, side * 90))
        model.add('4162', color='dark blue', pose=move(side * 100, -8, 110))
    # Preserve the canopy and add a compact underwing support.
    model.add('30602', color='trans brown', pose=move(0, 0, -20))
    model.add('3660b', color='light bluish grey', pose=move(0, 8, 110))
    model.add('3795', color='white', pose=move(0, -16, 160) @ along)
    tail = model.add('2419', color='yellow', pose=move(0, -16, 250))
    lower = model.attach('3665b', color='yellow', to=tail.stud[8],
                         by=('hole', 0), orient=spin(UP, 180))
    model.attach('3040b', color='yellow', to=lower.open[0],
                 by=('hole', 1), orient=ID)
    mount = model.attach('44728', color='white', to=front.stud.near((-10, 0, -70)),
                         by=('hole', 0), orient=ID)
    model.attach('3942b', color='black', to=mount.open[0],
                 by=('hole', 1), orient=spin((1, 0, 0), 90))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
