"""A 53-piece Christmas train, built exclusively from the source inventory."""
from brickagent import Assembly, ID, UP, move, spin


class Builder:
    """Seat a part at a planned location using an exact stud connection."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.placed = []

    def put(self, stem, color, xyz=(0, 0, 0), orient=ID):
        pose = move(*xyz) @ orient
        if not self.placed:
            result = self.model.add(stem, color=color, pose=pose)
        else:
            probe = Assembly('connector_probe').add(stem, pose=pose)
            result = None
            for source_kind, target_kind in [('hole', 'stud'), ('hole', 'open'),
                                              ('tube', 'stud'), ('tube', 'open'),
                                              ('stud', 'hole'), ('open', 'hole')]:
                for i, source in enumerate(getattr(probe, source_kind)):
                    for parent in self.placed:
                        for target in getattr(parent, target_kind):
                            if sum((a-b)**2 for a,b in zip(source.at, target.at)) < 1e-8:
                                if sum((a-b)**2 for a,b in zip(source.axis, target.axis)) < 1e-8:
                                    result = self.model.attach(stem, color=color, to=target,
                                                               by=(source_kind, i), orient=orient)
                                    break
                        if result is not None:
                            break
                    if result is not None:
                        break
                if result is not None:
                    break
            if result is None:
                raise ValueError(f'No seated connection for {stem} at {xyz}')
        self.placed.append(result)
        return result

    def wheels(self, z_positions):
        for z in z_positions:
            axle = self.put('4600', 'black', (0, 8, z))
            for side in range(2):
                self.model.attach('93595', color='black', to=axle.hinge[side], by=('hinge', 0))


def locomotive():
    b = Builder('locomotive')
    b.put('3460', 'red', (-10, 0, 0), spin(UP, 90))
    b.wheels((-60, 60))
    b.put('3460', 'red', (10, 0, 0), spin(UP, 90))
    b.put('3031', 'red', (0, -8, 0))
    rear = b.put('63082', 'black', (0, -8, 60), spin(UP, 180))
    for x in (-30, 30):
        b.put('60592c01', 'red', (x, -56, 20), spin(UP, 90))
    b.put('15068', 'dark green', (-20, -56, 20), spin(UP, -90))
    b.put('15068', 'dark green', (20, -56, 20), spin(UP, 90))

    # The bracket turns conventional round bricks into a horizontal boiler.
    b.put('99207', 'black', (0, -16, -30))
    barrel_rotation = spin((1, 0, 0), 90)
    b.put('6143', 'red', (0, -28, -68), barrel_rotation)
    b.put('6143', 'red', (0, -28, -92), barrel_rotation)

    # Inverted bracket rests on the front-facing boiler studs and turns upward.
    chimney_bracket = b.put('99780', 'red', (0, -38, -100),
                            spin((1, 0, 0), 90) @ spin(UP, 180))
    b.put('18674', 'white', (0, -28, -108), barrel_rotation)
    b.put('4740', 'pearl gold', (0, -28, -116), barrel_rotation)
    b.model.attach('3062b', color='red', to=chimney_bracket.open[0],
                   by=('tube', 0), orient=ID)
    return b.model, rear.ball[0]


def sweets_wagon():
    b = Builder('sweets_wagon')
    b.put('3795', 'red', orient=spin(UP, 90))
    b.wheels((-40, 40))
    front = b.put('3184', 'black', (0, -8, -50))
    rear = b.put('63082', 'black', (0, -8, 40), spin(UP, 180))
    for x in (-10, 10):
        b.put('6191', 'dark green', (x, -40, 0), spin(UP, 90 if x < 0 else -90))
    stem = b.put('3062b', 'white', (-10, -32, -50))
    lollipop = b.model.attach('3900', color='white', to=stem.open[0],
                              by=('post', 0), orient=spin((1, 0, 0), 90))
    b.model.attach('98138p0d', color='white', to=lollipop.open[0], by=('tube', 0))
    b.put('15470', 'bright pink', (-10, -8, 50))
    b.put('15470', 'reddish brown', (10, -8, 50))
    return b.model, front.ball[0], rear.ball[0]


def caboose():
    b = Builder('caboose')
    b.put('3795', 'red', orient=spin(UP, 90))
    b.wheels((-40, 40))
    front = b.put('3184', 'black', (0, -8, -50))
    b.put('3031', 'red', (0, -8, 0))
    for x in (-30, 30):
        for z in (-20, 20):
            b.put('60592c01', 'red', (x, -56, z), spin(UP, 90))
    b.put('88930', 'dark green', (-20, -56, 0), spin(UP, -90))
    b.put('88930', 'dark green', (20, -56, 0), spin(UP, 90))
    b.put('3633', 'pearl gold', (0, -24, 50))
    return b.model, front.ball[0]


def build():
    model = Assembly('Christmas_train_53')
    engine, engine_rear = locomotive()
    sweets, sweets_front, sweets_rear = sweets_wagon()
    coach, coach_front = caboose()
    e = model.add(engine)
    s = model.attach(sweets, to=e.connector(engine_rear), by=sweets_front, orient=spin(UP, -15))
    model.attach(coach, to=s.connector(sweets_rear), by=coach_front, orient=spin(UP, -30))
    return model


if __name__ == '__main__':
    from brickagent import check
    train = build()
    check(train)
    train.write('model.mpd')
