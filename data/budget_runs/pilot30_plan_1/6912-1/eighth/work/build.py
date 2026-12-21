"""Sixteen-piece yellow jet, using only the original inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('yellow_jet')
    along = spin(UP, 90)
    body = model.add('3832', color='yellow', pose=along)
    right = model.attach('50304', to=body.stud.near((10, 0, -10)),
                         by=('hole', 2), orient=along, color='yellow')
    left = model.attach('50305', to=body.stud.near((-10, 0, -10)),
                        by=('hole', 16), orient=spin(UP, -90), color='yellow')
    for wing, index in ((right, 13), (left, 6)):
        model.attach('4162', to=wing.stud[index], by=('hole', 0),
                     orient=ID if wing is right else spin(UP, 180), color='dark blue')
    spine = model.attach('3795', to=right.stud[1], by=('hole', 0),
                          orient=along, color='white')
    deck = model.attach('3022', to=body.stud.near((-10, 0, -70)),
                         by=('hole', 0), orient=ID, color='black')
    model.attach('30602', to=deck.stud[0], by=('hole', 0),
                 orient=ID, color='trans brown')
    nose = model.attach('44728', to=body.stud.near((-10, 0, -90)),
                         by=('hole', 0), orient=ID, color='white')
    model.attach('3942b', to=nose.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='black')
    tail_r = model.attach('41769', to=body.stud.near((10, 0, 70)),
                           by=('hole', 0), orient=along, color='dark blue')
    tail_l = model.attach('41770', to=body.stud.near((-10, 0, 70)),
                           by=('hole', 5), orient=spin(UP, -90), color='dark blue')
    center = model.attach('3794b', to=spine.stud.near((-10, -16, 70)),
                           by=('hole', 0), orient=ID, color='white')
    lower = model.attach('3040b', to=center.open[0], by=('hole', 1),
                          orient=ID, color='yellow')
    upper = model.attach('3040b', to=lower.stud[0], by=('hole', 0),
                          orient=ID, color='yellow')
    model.attach('54200', to=upper.stud[0], by=('hole', 0),
                 orient=ID, color='trans red')
    # The low nose bracket and the rear underside form the resting supports.
    resting = Assembly("model")
    resting.add(model, pose=spin((1, 0, 0), -6.6))
    return resting


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
