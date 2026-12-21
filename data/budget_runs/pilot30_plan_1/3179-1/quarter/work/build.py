"""A 26-piece yellow maintenance truck with an articulated work basket."""
from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly('compact utility truck')
    base = model.add('3033', pose=spin(UP, 90), color='dark bluish grey')

    # Four independent wheel holders below the six-stud-wide deck.
    for x in (-40, 40):
        for z in (-60, 60):
            rotation = ID if x > 0 else spin(UP, 180)
            # The holder's outer studs lie directly below the deck.
            target = base.hole.near((x + (10 if x > 0 else -10), 8, z + (10 if x > 0 else -10)))
            holder = model.attach('4488', to=target, by=('stud', 3),
                                  orient=rotation, color='black')
            rim = model.attach('6014a', to=holder.hinge[0], by=('hinge', 0),
                               color='light bluish grey')
            model.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Cab: sloped nose, transparent front and two tall rear pillars.
    for x in (-40, 0, 40):
        model.attach('3039', to=base.stud.near((x - 10, 0, -90)),
                     by=('hole', 1), orient=ID, color='yellow')
    glass = model.attach('4176', to=base.stud.near((-50, 0, -50)),
                         by=('hole', 1), orient=ID, color='trans brown')
    for x in (-50, 50):
        model.attach('3245a', to=base.stud.near((x, 0, -10)),
                     by=('hole', 0), orient=spin(UP, 90), color='yellow')
    model.attach('52031', to=glass.open[1], by=('hole', 7),
                 orient=ID, color='yellow')

    # A cabinet supports the boom, combining storage and its mounting pedestal.
    cabinet = model.attach('4532', to=base.stud.near((-50, 0, 70)),
                           by=('hole', 0), orient=spin(UP, -90), color='light bluish grey')
    model.attach('4533', to=cabinet.hinge[0], by=('hinge', 0),
                 orient=spin(UP, 180), color='white')
    cap = model.attach('3795', to=cabinet.stud.near((-50, -48, 50)),
                       by=('hole', 0), orient=ID, color='yellow')
    boom = model.attach('30388', to=cap.stud.near((30, -56, 50)),
                        by=('hole', 0), orient=spin(UP, 90), color='light bluish grey')
    elbow = model.attach('30386', to=boom.hinge[0], by=('hinge', 1),
                         orient=spin(UP, 90) @ spin((0, 0, 1), 90), color='light bluish grey')
    model.attach('51858', to=elbow.hinge[0], by=('hinge', 0),
                 orient=spin(UP, 180), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    truck = build()
    check(truck)
    truck.write('model.mpd')
