"""A 15-piece Galactic Peace Keeper built only from the original inventory."""

from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Galactic Peace Keeper compact')
    quarter = spin(UP, 90)
    reverse = spin(UP, 180)

    # A longitudinal keel supports the raised nose and the rear hull.
    base = model.add('3034', color='blue', pose=quarter)
    prow = model.attach('3747a', to=base.stud.near((-10, 0, -70)),
                        by=('hole', 0), orient=ID, color='blue')
    model.attach('4856', to=prow.stud.near((10, -24, -70)),
                 by=('hole', 0), orient=reverse, color='black')
    rear = model.attach('4854', to=base.stud.near((10, 0, 50)),
                        by=('hole', 0), orient=quarter, color='blue')
    cross = model.attach('3460', to=rear.open.near((-30, -24, 70)),
                         by=('hole', 2), orient=ID, color='black')

    # Each headlight brick supports one of the large printed side panels.
    for side in (-1, 1):
        ori = quarter if side == -1 else reverse
        wing = model.attach('2450', to=cross.stud.near((side * 70, -32, 70)),
                            by=('hole', 0 if side == -1 else 5),
                            orient=ori, color='blue')
        holder = model.attach('4070', to=wing.stud.near((side * 70, -40, 70)),
                              by=('hole', 1), orient=ID, color='blue')
        panel_ori = spin((1, 0, 0), 90) @ (reverse if side == -1 else quarter)
        model.attach('2468p53' if side == -1 else '2468p54',
                     to=holder.open[0], by=('hole', 0), orient=panel_ori, color='black')

    # The window frame doubles as a bulkhead and canopy support.
    window = model.attach('4033', to=rear.open.near((-30, -24, 50)),
                          by=('hole', 0), orient=ID, color='blue')
    model.attach('4854', to=rear.open.near((-30, -24, 110)),
                 by=('hole', 0), orient=ID, color='blue')
    hinge = model.attach('4315', to=window.open[0],
                         by=('hole', 0), orient=ID, color='blue')
    model.attach('2507', to=hinge.hinge[0], by=('hinge', 0),
                 orient=ID, color='trans red')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
