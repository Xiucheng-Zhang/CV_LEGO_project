"""A sixteen-piece Super Soarer, retaining the swept wings and nose cone."""
from brickagent import Assembly, ID, UP, spin


def build():
    m = Assembly('Super Soarer — sixteen pieces')
    longitudinal = spin(UP, 90)
    body = m.add('3832', color='yellow', pose=longitudinal)
    # Extend the fuselage ahead of the wings with the white plate.
    forebody = m.attach('3795', to=body.stud.near((10, 0, -50)),
                     by=('hole', 10), orient=longitudinal, color='white')
    # The original large swept plates supply nearly all of the wing silhouette.
    right = m.attach('50304', to=body.stud.near((10, 0, 10)),
                     by=('hole', 16), orient=spin(UP, 90), color='yellow')
    left = m.attach('50305', to=body.stud.near((-10, 0, 10)),
                    by=('hole', 7), orient=spin(UP, -90), color='yellow')
    for wing in (right, left):
        m.attach('4162', to=wing.stud[7 if wing is right else 0],
                 by=('hole', 7 if wing is right else 0), orient=ID, color='dark blue')
    m.attach('43723', to=right.hole[9], by=('stud', 2), orient=ID, color='white')
    m.attach('43722', to=left.hole[0], by=('stud', 2), orient=ID, color='white')
    nose = m.attach('30414', to=forebody.stud.near((-10, -8, -150)),
                    by=('hole', 1), orient=ID, color='black')
    m.attach('3942b', to=nose.open[1], by=('hole', 1),
             orient=spin((1, 0, 0), 90), color='black')
    m.attach('30602', to=nose.stud[1], by=('hole', 0), orient=ID, color='trans brown')
    tail = m.attach('2419', to=body.stud.near((-10, 0, 70)),
                    by=('hole', 4), orient=ID, color='yellow')
    center = m.attach('3794b', to=tail.stud[4], by=('hole', 0), orient=ID, color='white')
    lower = m.attach('3665b', to=center.open[0], by=('hole', 0),
                     orient=spin(UP, 180), color='yellow')
    upper = m.attach('3040b', to=lower.open[0], by=('hole', 1), orient=ID, color='yellow')
    m.attach('54200', to=upper.stud[0], by=('hole', 0), orient=ID, color='trans red')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
