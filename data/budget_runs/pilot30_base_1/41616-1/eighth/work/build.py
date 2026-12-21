from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Hermione compact')
    base = model.add('3958', color='black')
    front = model.attach('3010pzl', to=base.stud.near((-30, 0, -10)),
                         by=('hole', 0), orient=ID, color='dark bluish grey')
    back = model.attach('3010pzl', to=base.stud.near((30, 0, 10)),
                        by=('hole', 0), orient=spin(UP, 180), color='dark bluish grey')
    shirt = model.attach('3004pz3', to=front.stud[1], by=('hole', 0),
                         orient=ID, color='light bluish grey')
    rear = model.attach('3010', to=back.stud[3], by=('hole', 0),
                        orient=ID, color='light bluish grey')
    core = model.attach('22885', to=shirt.stud[0], by=('hole', 0),
                        orient=ID, color='light bluish grey')
    model.add('2357', pose=move(-30, -88, 10) @ spin(UP, -90),
              color='reddish brown')
    model.add('2357', pose=move(30, -88, 10) @ spin(UP, 180),
              color='reddish brown')
    face_rotation = spin((1, 0, 0), 90)
    face = model.attach('3020', to=core.open[0], by=('hole', 3),
                        orient=face_rotation, color='tan')
    eyes = model.attach('92593', to=face.stud[1], by=('hole', 0),
                        orient=face_rotation, color='tan')
    model.attach('2431', to=face.stud[0], by=('hole', 0),
                 orient=face_rotation, color='tan')
    for stud in eyes.stud:
        model.attach('98138pz1', to=stud, by=('tube', 0),
                     orient=face_rotation, color='black')
    cap = model.attach('3020', to=core.stud[0], by=('hole', 3),
                       orient=spin(UP, 90), color='reddish brown')
    model.attach('15068', to=cap.stud.near((-10, -96, 10)), by=('hole', 0),
                 orient=spin(UP, -90), color='reddish brown')
    model.attach('15068', to=cap.stud.near((10, -96, -10)), by=('hole', 0),
                 orient=spin(UP, 90), color='reddish brown')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
