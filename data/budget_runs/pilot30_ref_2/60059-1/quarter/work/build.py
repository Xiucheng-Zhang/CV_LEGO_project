"""A sparse six-wheel logging truck, using only the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('logging_truck')
    longitudinal = spin(UP, 90)

    # Two compact end plates support a pair of long chassis rails.
    model.add('3795', color='light bluish grey', pose=move(0, 8, -200) @ longitudinal)
    model.add('3795', color='light bluish grey', pose=move(0, 8, 40) @ longitudinal)
    # The long bricks bridge the gap between the two end plates.
    for x in (-10, 10):
        model.add('2465', color='black', pose=move(x, -24, -40) @ longitudinal)

    # All three axles retain separate rims and rubber tyres.
    for z in (-200, 0, 80):
        for side in (-1, 1):
            mount = model.add('4488', color='black',
                              pose=move(side * 20, 0, z) @ spin(UP, 0 if side == 1 else 180))
            rim = model.attach('6014a', to=mount.hinge[0], by=('hinge', 0),
                               orient=spin(UP, 90 if side == 1 else -90), color='light bluish grey')
            model.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Two crossmembers carry the tall stakes around the open log bed.
    for z in (-110, 30):
        cross = model.add('3666', color='green', pose=move(0, -32, z))
        for x in (-50, 50):
            model.attach('87617', to=cross.stud.near((x, -32, z)), by=('tube', 0),
                         orient=spin(UP, -90 if x < 0 else 90), color='black')

    # Wide cab with a green nose, yellow stripe, black grille, and clear screen.
    model.add('3032', color='green', pose=move(0, -32, -220))
    nose = model.add('87609', color='green', pose=move(0, -48, -270))
    model.add('3666', color='yellow', pose=move(0, -56, -270))
    model.attach('6636', to=nose.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='black')
    model.add('4176', color='trans clear', pose=move(0, -104, -250))
    for x in (-40, 40):
        model.add('87544', color='green', pose=move(x, -104, -190))
    model.add('52031', color='green', pose=move(0, -120, -190))

    # A tall yellow pedestal and two locked boom sections.
    lower = model.add('3941', color='yellow', pose=move(0, -48, 100))
    upper = model.attach('3941', to=lower.stud[0], by=('hole', 0), orient=ID, color='yellow')
    cap = model.attach('6232', to=upper.stud[0], by=('hole', 0), orient=ID, color='yellow')
    axle = model.attach('32062', to=cap.cross[0], by=('axle', 0),
                        orient=spin((0, 0, 1), 90), slide=10, color='red')
    hinge = model.attach('30552', to=axle.axle[0], by=('cross', 0),
                         orient=spin((1, 0, 0), -90), slide=10, color='black')
    arm = model.attach('30387', to=hinge.hinge[0], by=('hinge', 1),
                       orient=spin((1, 0, 0), -45) @ spin(UP, -90), color='yellow')
    tip = model.attach('30387', to=arm.hinge[0], by=('hinge', 1),
                       orient=spin(UP, -90), color='yellow')
    holder = model.attach('48336', to=tip.hole[3], by=('stud', 0),
                          orient=ID, color='black')
    for side in (-1, 1):
        model.attach('92220', to=holder.bar[0], by=('clip', 0), slide=side * 10,
                     orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
