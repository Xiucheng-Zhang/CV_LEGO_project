"""A 17-piece Formula 1 car using only the original model's inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Formula 1 - 17 pieces')
    longitudinal = spin(UP, 90)
    chassis = model.add('2445', color='dark bluish grey', pose=longitudinal)

    # The yellow spine overlaps the grey chassis. Its front supports the nose,
    # while the exposed grey section behind it suggests the cockpit.
    body = model.attach('3034', to=chassis.stud.near((-10, 0, -90)),
                        by=('hole', 1), orient=longitudinal, color='yellow')
    nose = model.attach('3298', to=body.stud.near((-10, -8, -90)),
                        by=('hole', 2), orient=ID, color='yellow')
    # The nose bridges the front wing to the chassis, extending the wheelbase.
    front = model.attach('3666', to=nose.hole[0], by=('stud', 2),
                         orient=ID, color='yellow')
    rear = model.attach('3795', to=chassis.stud.near((-10, 0, 110)),
                        by=('hole', 4), orient=ID, color='yellow')

    for wing, z in ((front, -120), (rear, 120)):
        for side in (-1, 1):
            orientation = spin(UP, side * 90)
            # One stud on each front mount and both on each rear mount seat
            # beneath the wing. The pins point out toward the exposed wheels.
            mount = model.attach('2458',
                                 to=wing.hole.near((side * 50, 0, z - 10)),
                                 by=('stud', 0 if side == 1 else 1),
                                 orient=orientation, color='light bluish grey')
            rim_orientation = spin(UP, -side * 90)
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0),
                               orient=rim_orientation, slide=0,
                               color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                         orient=rim_orientation, color='rubber black')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
