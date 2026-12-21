"""A 26-piece repair truck retaining the glazed cab and folding bucket lift."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact repair truck')
    along = spin(UP, 90)
    base = model.add('3029', color='light bluish grey', pose=along)

    # Four complete wheels, with the original single-wheel bearing plates.
    for z in (-80, 80):
        for x in (-20, 20):
            rotation = ID if x > 0 else spin(UP, 180)
            # The bearing studs meet the underside of the chassis.
            local = (-10, 0, -10) if x > 0 else (10, 0, 10)
            mount = model.attach(
                '4488', color='black',
                to=base.hole.near((x + local[0], 8, z + local[2])),
                by=('stud', 0), orient=rotation)
            rim = model.attach('6014a', color='light bluish grey',
                               to=mount.hinge[0], by=('hinge', 0))
            model.attach('6015', color='rubber black',
                         to=rim.fixed[0], by=('fixed', 0))

    spacer = model.attach('3003', color='yellow',
                          to=base.stud.near((10, 0, -10)),
                          by=('hole', 0), orient=along)
    bed = model.attach('3033', color='dark bluish grey',
                       to=spacer.stud.near((10, -24, -10)),
                       by=('hole', 14), orient=along)

    # A broad yellow nose ties the three bonnet slopes together.
    support = model.attach('3002', color='light bluish grey',
                           to=base.stud.near((10, 0, -110)),
                           by=('hole', 0), orient=along)
    nose = model.attach('3795', color='yellow',
                        to=support.stud[0],
                        by=('hole', 6), orient=ID)
    slopes = []
    for x in (-40, 0, 40):
        slopes.append(model.attach('3039', color='yellow',
                      to=nose.stud.near((x - 10, -32, -110)),
                      by=('hole', 1), orient=ID))
    glass = model.attach('4176', color='trans brown',
                         to=slopes[0].stud[0], by=('hole', 0), orient=ID)
    model.attach('52031', color='yellow', to=glass.open[1],
                 by=('hole', 7), orient=ID)

    # A tall brick forms the lift pedestal, freeing the rear bed.
    pedestal = model.attach('3245a', color='yellow',
                            to=bed.stud.near((30, -32, 30)),
                            by=('hole', 0), orient=along)
    boom = model.attach('30388', color='light bluish grey',
                       to=pedestal.stud[0], by=('hole', 0), orient=along)
    elbow = model.attach('30386', color='light bluish grey',
                        to=boom.hinge[0], by=('hinge', 1),
                        orient=spin((1, 0, 0), -90) @ along)
    model.attach('51858', color='white', to=elbow.hinge[0],
                 by=('hinge', 0), orient=spin(UP, 180))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
