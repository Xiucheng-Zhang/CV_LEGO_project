"""A compact 26-piece version of the yellow bucket repair truck."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact repair truck')
    turn = spin(UP, 90)
    chassis = model.add('3029', color='light bluish grey', pose=turn)

    # The narrow chassis ties together the four independent wheel mounts.
    for x in (-20, 20):
        for z in (-80, 80):
            orient = ID if x > 0 else spin(UP, 180)
            # Attach a top stud to an underside hole of the chassis.
            sx = x - 10 if x > 0 else x + 10
            sz = z - 10 if x > 0 else z + 10
            mount = model.attach('4488', to=chassis.hole.near((sx, 8, sz)),
                                 by=('stud', 0), orient=orient, color='black')
            rim = model.attach('6014a', to=mount.hinge[0], by=('hinge', 0),
                               orient=spin(UP, 90 if x > 0 else -90),
                               color='light bluish grey')
            model.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    spacer = model.attach('3003', to=chassis.stud.near((-10, 0, -10)),
                          by=('hole', 0), orient=ID, color='yellow')
    base = model.attach('3033', to=spacer.stud[0], by=('hole', 33),
                        orient=turn, color='dark bluish grey')

    # The broad yellow bonnet supports the six-wide windscreen.
    slopes = []
    for x in (-40, 0, 40):
        slopes.append(model.attach('3039', to=base.stud.near((x-10, -32, -110)),
                                   by=('hole', 0), orient=ID, color='yellow'))
    glass = model.attach('4176', to=slopes[0].stud[0], by=('hole', 0),
                         orient=ID, color='trans brown')
    roof = model.attach('52031', to=glass.open[1], by=('hole', 7), orient=ID, color='yellow')
    # The rear cab posts connect directly to the underside of the roof.
    for hole in (5, 12):
        model.attach('3245a', to=roof.hole[hole], by=('stud', 0),
                     orient=turn, color='yellow')

    # A cupboard doubles as the pedestal for the articulated service boom.
    cupboard = model.attach('4532', to=base.stud.near((10, -32, 30)),
                            by=('hole', 0), orient=turn, color='light bluish grey')
    boom = model.attach('30388', to=cupboard.stud.near((30, -80, 30)),
                        by=('hole', 0), orient=turn, color='light bluish grey')
    elbow = model.attach('30386', to=boom.hinge[0], by=('hinge', 1),
                         orient=spin((1, 0, 0), -90) @ turn, color='light bluish grey')
    model.attach('51858', to=elbow.hinge[0], by=('hinge', 0),
                 orient=spin(UP, 180), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
