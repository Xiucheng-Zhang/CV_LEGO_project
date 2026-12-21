from brickagent import Assembly, ID, UP, spin


def build():
    """A compact Thanos using fourteen pieces from the original inventory."""
    model = Assembly('Thanos, fourteen pieces')
    base = model.add('3958', color='black')
    lower = model.attach('3010', to=base.stud.near((-30, 0, -10)),
                         by=('hole', 0), orient=ID, color='dark blue')
    belt = model.attach('3020', to=lower.stud[0], by=('hole', 0),
                        orient=ID, color='black')
    chest = model.attach('3010py0', to=belt.stud[0], by=('hole', 0),
                         orient=ID, color='dark blue')
    arm = model.attach('99780', to=belt.stud[7], by=('hole', 0),
                       orient=spin(UP, 90), color='black')
    front = spin((1, 0, 0), 90)
    model.attach('3069bpzj', to=arm.open[0], by=('hole', 0),
                 orient=spin((0, 0, 1), 90), color='pearl gold')
    model.attach('85984', to=belt.stud[1], by=('hole', 1),
                 orient=ID, color='medium lavender')
    # The crown ties the front and rear head supports into one rigid assembly.
    core = model.attach('22885', to=chest.stud[1], by=('hole', 0),
                        orient=ID, color='light bluish grey')
    cap = model.attach('3020', to=core.stud[0], by=('hole', 2),
                       orient=ID, color='medium lavender')
    rear = model.attach('22885', to=cap.hole[5], by=('stud', 0),
                        orient=spin(UP, 180), color='light bluish grey')
    face = model.attach('3020', to=core.open[0], by=('hole', 3),
                        orient=front, color='medium lavender')
    model.attach('87079', to=rear.open[0], by=('hole', 3),
                 orient=spin((1, 0, 0), -90) @ spin(UP, 180), color='medium lavender')
    for idx in (0, 6):
        model.attach('98138pz0', to=face.stud[idx], by=('tube', 0),
                     orient=front, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
