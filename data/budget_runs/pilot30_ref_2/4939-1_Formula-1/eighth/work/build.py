"""Seventeen-piece Formula 1 car using the original inventory."""
from math import atan2, degrees
from brickagent import Assembly, ID, UP, move, spin


def build():
    car = Assembly('formula_1')

    def seated(stem, color, xyz, orient, support, source='hole', target='stud'):
        # Select the exact coincident connectors for the requested stud-grid pose.
        probe = Assembly('probe').add(stem, pose=move(*xyz) @ orient)
        for index, a in enumerate(getattr(probe, source)):
            for b in getattr(support, target):
                if sum((u-v)**2 for u, v in zip(a.at, b.at)) < 1e-8:
                    return car.attach(stem, to=b, by=(source, index),
                                      orient=orient, color=color)
        raise ValueError(f'No seated connection for {stem} at {xyz}')

    longways = spin(UP, 90)
    chassis = car.add('3035', color='dark bluish grey', pose=longways)
    nose = seated('3034', 'yellow', (0, -8, -100), longways, chassis)
    front = seated('3666', 'yellow', (0, -16, -170), ID, nose)
    seated('3010', 'yellow', (0, -24, 70), ID, chassis)
    seated('3298', 'yellow', (0, -32, -110), ID, nose)

    for wing, z, y, width in ((front, -160, -8, 50), (chassis, 60, 8, 30)):
        for side in (-1, 1):
            mount = seated('2458', 'light bluish grey', (side*width, y, z),
                           spin(UP, side*90), wing, 'stud', 'hole')
            rim = car.attach('55981', to=mount.pin[0], by=('socket', 0),
                             orient=spin(UP, -side*90), slide=9,
                             seat='center', color='light bluish grey')
            car.attach('30648', to=rim.fixed[0], by=('fixed', 0),
                       color='rubber black')

    # The two plate levels differ by 16 LDU. Pitch the chassis so all four
    # wheel centers share the same height above the ground.
    model = Assembly('model')
    model.add(car, pose=spin((1, 0, 0), degrees(atan2(16, 220))))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
