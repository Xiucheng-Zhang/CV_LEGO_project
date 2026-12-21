from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Super Soarer — 16 pieces')
    # A transverse spar ties the two wings to the long central fuselage.
    spar = model.add('3832', color='yellow')
    along = spin(UP, 90)
    body = model.attach('3832', to=spar.stud.near((-10, 0, -10)),
                        by=('hole', 9), orient=along, color='yellow')
    # Use placements derived from the intended stud positions, keeping the
    # broad pentagonal wing planform and its blue trailing edges.
    right = model.add('50304', pose=move(100, -8, -10) @ along, color='yellow')
    left = model.add('50305', pose=move(-100, -8, -10) @ spin(UP, -90), color='yellow')
    model.add('4162', pose=move(100, -16, 10), color='dark blue')
    model.add('4162', pose=move(-100, -16, 10), color='dark blue')
    front = model.add('3795', pose=move(0, -16, -80) @ along, color='white')
    model.add('30602', pose=move(0, -16, -80), color='trans brown')
    model.add('30602', pose=move(0, -16, -40) @ spin(UP, 180), color='trans brown')
    bracket = model.attach('44728', to=front.stud.near((-10, -16, -130)),
                           by=('hole', 0), orient=ID, color='white')
    model.attach('3942b', to=bracket.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='black')
    tail = model.add('2419', pose=move(0, -16, 110), color='yellow')
    center = model.attach('3794b', to=tail.stud[4], by=('hole', 0), orient=ID, color='white')
    fin = model.attach('3040b', to=center.open[0], by=('hole', 1), orient=ID, color='yellow')
    fin_top = model.attach('3040b', to=fin.stud[0], by=('hole', 0), orient=ID, color='yellow')
    model.attach('54200', to=fin_top.stud[0], by=('hole', 0), orient=ID, color='trans red')
    # Rest the nose bracket and the rear edge of the wing spar on one plane.
    scene = Assembly('Super Soarer')
    scene.add(model, pose=spin((1, 0, 0), -2.7927023657))
    return scene


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
