from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Hermione, sixteen pieces')
    grey = 'light bluish grey'
    brown = 'reddish brown'
    base = model.add('3958', color='black')
    skirt = model.attach('3001', to=base.stud.near((-30, 0, -10)), by=('hole', 0), orient=ID, color='dark bluish grey')
    torso = model.attach('3004pz3', to=skirt.stud.near((-10, -24, -10)), by=('hole', 0), orient=ID, color=grey)
    back = model.attach('11211', to=skirt.stud.near((10, -24, 10)), by=('hole', 0), orient=spin(UP, 180), color=grey)
    head = model.attach('22885', to=torso.stud[0], by=('hole', 0), orient=ID, color=grey)
    front = spin((1, 0, 0), 90)
    face = model.attach('3020', to=head.open[0], by=('hole', 3), orient=front, color='tan')
    for x in (-30, 30):
        model.attach('98138pz1', to=face.stud.near((x, -58, -28)), by=('tube', 0), orient=front, color='black')
    cap = model.attach('3020', to=head.stud[0], by=('hole', 2), orient=ID, color=brown)
    for x in (-30, 10):
        model.attach('15068', to=cap.stud.near((x, -96, -10)), by=('hole', 2), orient=ID, color=brown)
    for x in (-30, 10):
        model.attach('15068', to=face.stud.near((x, -78, -28)), by=('hole', 2), orient=front, color=brown)
    rear = spin((1, 0, 0), -90) @ spin(UP, 90)
    model.attach('3020', to=back.open[0], by=('hole', 6), orient=rear, color=brown)
    hand = model.attach('11476', to=skirt.stud.near((30, -24, -10)), by=('hole', 0), orient=ID, color='tan')
    model.attach('30374', to=hand.clip[0], by=('bar', 0), color='dark brown')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
