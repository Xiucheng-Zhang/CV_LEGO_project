"""A compact logging truck using 23 pieces from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_logging_truck')
    longitudinal = spin(UP, 90)
    rails = [model.add('2465', pose=move(x, 0, 0) @ longitudinal,
                       color='black') for x in (-10, 10)]

    # Four complete rolling wheels, carried by the two long chassis rails.
    for side, rail in zip((-1, 1), rails):
        for z in (-120, 120):
            holder = model.attach(
                '4488', to=rail.hole.near((side * 10, 24, z - 10)),
                by=('stud', 0 if side == 1 else 1), orient=ID if side == 1 else spin(UP, 180),
                color='black')
            rim = model.attach('6014a', to=holder.hinge[0],
                               by=('hinge', 0), color='light bluish grey')
            model.attach('87697', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')

    # A broad green nose joins the rails; the original glazing and curved roof
    # retain the cab's characteristic width and color.
    nose = model.add('87609', pose=move(0, -16, -150), color='green')
    model.add('3032', pose=move(0, -8, 0) @ longitudinal, color='green')
    windscreen = model.attach('4176', to=nose.stud[0],
                              by=('hole', 2), orient=ID, color='trans clear')
    model.attach('52031', to=windscreen.open[0], by=('hole', 13),
                 orient=spin(UP, 180), color='green')

    # Round pedestal with an axle-supported locking elbow and two yellow booms.
    lower = model.add('3941', pose=move(0, -24, 120), color='yellow')
    axle = model.attach('32062', to=lower.cross[0], by=('axle', 0),
                        orient=spin((0, 0, 1), -90), slide=14,
                        color='red')
    elbow = model.attach('30552', to=axle.axle[0], by=('cross', 0),
                         orient=spin((1, 0, 0), -90), slide=-10,
                         color='black')
    boom_orientation = spin((1, 0, 0), -45) @ spin(UP, -90)
    boom = model.attach('30387', to=elbow.hinge[0], by=('hinge', 1),
                        orient=boom_orientation, color='yellow')
    model.attach('30387', to=boom.hinge[0], by=('hinge', 1),
                 orient=spin(UP, -90), color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
