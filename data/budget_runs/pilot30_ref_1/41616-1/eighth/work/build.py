"""Sixteen-piece Hermione, retaining her eyes, brown bob and uniform."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Hermione — sixteen pieces')
    skirt = model.add('3001', color='dark bluish grey')
    shirt = model.attach('3004pz3', to=skirt.stud[2], by=('hole', 0), orient=ID, color='light bluish grey')
    shoulders = model.attach('3020', to=shirt.stud[0], by=('hole', 2), orient=ID, color='light bluish grey')
    front = model.attach('22885', to=shoulders.stud[2], by=('hole', 0), orient=ID, color='light bluish grey')
    back = model.attach('22885', to=shoulders.stud[5], by=('hole', 0), orient=spin(UP, 180), color='light bluish grey')
    left = model.attach('22885', to=shoulders.stud[1], by=('hole', 0), orient=spin(UP, -90), color='light bluish grey')
    right = model.attach('22885', to=shoulders.stud[6], by=('hole', 0), orient=spin(UP, 90), color='light bluish grey')
    face = model.attach('3020', to=front.open[0], by=('hole', 3), orient=spin((1, 0, 0), 90), color='tan')
    for index in (0, 6):
        model.attach('98138pz1', to=face.stud[index], by=('tube', 0), orient=spin((1, 0, 0), 90), color='black')
    model.attach('3020', to=back.open[0], by=('hole', 4), orient=spin((1, 0, 0), -90), color='reddish brown')
    for side, angle in ((left, -90), (right, 90)):
        model.attach('15068', to=side.open[0], by=('hole', 3), orient=spin(UP, angle) @ spin((1, 0, 0), 90) @ spin(UP, 180), color='reddish brown')
    cap = model.attach('3710', to=back.stud[1], by=('hole', 1), orient=ID, color='reddish brown')
    for index in (0, 2):
        model.attach('15068', to=cap.stud[index], by=('hole', 0), orient=ID, color='reddish brown')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
