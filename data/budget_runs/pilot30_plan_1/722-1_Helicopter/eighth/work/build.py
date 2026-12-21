from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('reduced red helicopter')
    floor = model.add('3795', color='red')
    turn = spin(UP, 90)
    front = spin(UP, -90)

    # Two transverse landing supports, with a longitudinal skid on each end.
    supports = []
    for index in (2, 8):
        supports.append(model.attach('3010', to=floor.hole[index],
                                     by=('stud', 2), orient=turn,
                                     color='light grey'))
    for i in (0, 3):
        model.attach('3666', to=supports[0].hole[i], by=('stud', 1),
                     orient=ID, color='red')

    model.attach('3678a', to=floor.stud[0], by=('hole', 2),
                 orient=front, color='trans clear')
    body = model.attach('3001', to=floor.stud[4], by=('hole', 0),
                        orient=ID, color='red')
    pedestal = model.attach('3003', to=body.stud[0], by=('hole', 0),
                            orient=ID, color='red')
    tail = model.attach('3008', to=body.stud[4], by=('hole', 0),
                        orient=ID, color='red')
    fin = model.attach('3039', to=tail.stud[6], by=('hole', 2),
                       orient=front, color='red')
    model.attach('3024', to=fin.stud[0], by=('hole', 0),
                 orient=ID, color='trans yellow')

    mast = model.attach('3005', to=pedestal.stud[0], by=('hole', 0),
                        orient=ID, color='red')
    rotor_angle = ID
    rotor = model.attach('3461', to=mast.stud[0], by=('hole', 9),
                         orient=rotor_angle, color='yellow')
    model.attach('3460', to=rotor.stud[1], by=('hole', 7),
                 orient=rotor_angle, color='red')
    model.attach('3460', to=rotor.stud[6], by=('hole', 0),
                 orient=rotor_angle, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
