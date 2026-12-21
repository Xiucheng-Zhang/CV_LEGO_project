from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_red_helicopter')
    floor = model.add('3036', color='red')
    # Continuous runners also support the wide cabin floor.
    for z in (-50, 50):
        model.attach('3008', to=floor.hole.near((-70, 8, z)),
                     by=('stud', 0), orient=ID, color='red')
    # A broad sloping canopy rests on a six-stud transparent front wall.
    model.add('3010', pose=move(-70, -24, -20) @ spin(UP, -90),
              color='trans clear')
    model.add('3004', pose=move(-70, -24, 40) @ spin(UP, -90),
              color='trans clear')
    model.add('3939', pose=move(-30, -48, 0) @ spin(UP, -90),
              color='trans clear')
    lower = model.attach('3001', to=floor.stud.near((30, 0, 30)),
                         by=('hole', 0), orient=spin(UP, -90), color='red')
    upper = model.attach('3001', to=lower.stud.near((30, -24, 10)),
                         by=('hole', 5), orient=ID, color='red')
    boom = model.attach('3008', to=upper.stud.near((50, -48, 10)),
                        by=('hole', 0), orient=ID, color='red')
    mast = model.attach('3003', to=boom.stud[0], by=('hole', 3),
                        orient=ID, color='red')
    rotation = spin(UP, 30)
    hub = model.attach('3461', to=mast.stud[0], by=('hole', 9),
                       orient=rotation, color='yellow')
    model.attach('3460', to=hub.stud[6], by=('hole', 0),
                 orient=rotation, color='red')
    model.attach('3460', to=hub.stud[1], by=('hole', 7),
                 orient=rotation, color='red')
    fin = model.attach('3298', to=boom.stud[5], by=('hole', 0),
                       orient=spin(UP, -90), color='red')
    model.attach('3461', to=fin.stud[0], by=('hole', 9),
                 orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
