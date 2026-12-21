"""A 29-piece red helicopter, using only the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('reduced_helicopter')
    front = spin(UP, -90)
    rear = spin(UP, 90)
    floor = model.add('3036', color='red')

    # The four inclined legs connect both skids to the cabin floor.
    legs = []
    for z in (-50, 50):
        for x in (-30, 30):
            legs.append(model.attach('3040a', to=floor.hole.near((x, 8, z)),
                                     by=('stud', 0), orient=front, color='light grey'))
        model.attach('3008', to=legs[-2].hole[2], by=('stud', 2),
                     orient=ID, color='red')

    for z in (-40, 0, 40):
        model.attach('3678a', to=floor.stud.near((-70, 0, z+10)),
                     by=('hole', 0), orient=front, color='trans clear')
    # The glass roof spans the windshield's outside upper studs.
    model.add('3939', pose=move(-10, -72, 0) @ front, color='trans clear')
    for z, angle in ((-50, 0), (50, 180)):
        model.add('3010p04', pose=move(40, -24, z) @ spin(UP, angle), color='light grey')
    lower = model.add('3001', pose=move(40, -24, 0), color='red')
    upper = model.attach('3001', to=lower.stud[0], by=('hole', 0), orient=ID, color='red')
    engine = model.add('3298', pose=move(50, -72, -20) @ rear, color='red')
    model.attach('3298', to=engine.stud[0], by=('hole', 2), orient=rear, color='red')
    mast_base = model.attach('3003', to=upper.stud[0], by=('hole', 0), orient=ID, color='red')
    mast = model.attach('3005', to=mast_base.stud[0],
                        by=('hole', 0), orient=ID, color='red')
    hub = model.attach('3461', to=mast.stud[0], by=('hole', 9),
                       orient=spin(UP, 30), color='yellow')
    # Each main blade has a broad root and a long, narrow overlapping tip.
    rotor_angle = spin(UP, 30)
    root_a = model.attach('3795', to=hub.stud[0], by=('hole', 10),
                          orient=rotor_angle, color='red')
    root_b = model.attach('3795', to=hub.stud[7], by=('hole', 0),
                          orient=rotor_angle, color='red')
    model.attach('3460', to=root_a.stud[0], by=('hole', 6),
                 orient=rotor_angle, color='red')
    model.attach('3460', to=root_b.stud[10], by=('hole', 1),
                 orient=rotor_angle, color='red')

    boom = model.attach('3008', to=upper.stud.near((60, -48, 10)),
                        by=('hole', 0), orient=ID, color='red')
    extension = model.attach('3008', to=boom.hole[7], by=('stud', 0),
                             orient=ID, color='red')
    tail_end = model.attach('3298', to=extension.stud[7], by=('hole', 4),
                            orient=front, color='red')
    model.attach('3461', to=tail_end.stud[1], by=('hole', 9),
                 orient=ID, color='yellow')
    model.attach('3020', to=extension.stud[3], by=('hole', 2),
                 orient=rear, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    helicopter = build()
    check(helicopter)
    helicopter.write('model.mpd')
