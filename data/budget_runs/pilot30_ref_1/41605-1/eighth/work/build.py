"""A fourteen-piece, compact BrickHeadz Thanos."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Thanos compact')
    base = model.add('3958', color='black')
    lower_body = model.attach('3010', to=base.stud.near((-30, 0, 10)),
                              by=('hole', 0), orient=ID, color='dark blue')
    belt = model.attach('3022', to=lower_body.stud[1], by=('hole', 1),
                        orient=ID, color='pearl gold')
    front = model.attach('3010py0', to=belt.stud[0],
                         by=('hole', 1), orient=ID, color='dark blue')
    back = model.attach('3010', to=belt.stud[1],
                        by=('hole', 1), orient=ID, color='dark blue')
    head_front = model.attach('22885', to=front.stud[1], by=('hole', 0),
                             orient=ID, color='light bluish grey')
    head_back = model.attach('22885', to=back.stud[2], by=('hole', 0),
                            orient=spin(UP, 180), color='light bluish grey')
    face_rotation = spin((1, 0, 0), 90)
    face = model.attach('3020', to=head_front.open[0], by=('hole', 3),
                        orient=face_rotation, color='medium lavender')
    model.attach('87079', to=head_back.open[0], by=('hole', 3),
                 orient=spin((1, 0, 0), -90) @ spin(UP, 180),
                 color='medium lavender')
    model.attach('3020', to=head_front.stud[0], by=('hole', 2),
                 orient=ID, color='medium lavender')
    for x in (-30, 30):
        model.attach('98138pz0', to=face.stud.near((x, -66, -28)),
                     by=('tube', 0), orient=face_rotation, color='black')
    model.attach('85984', to=front.stud[0], by=('hole', 1),
                 orient=ID, color='medium lavender')
    model.attach('3022', to=front.stud[3], by=('hole', 0),
                        orient=ID, color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
