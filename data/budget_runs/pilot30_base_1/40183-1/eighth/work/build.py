"""A compact, nineteen-piece Bricktober town hall."""
from brickagent import Assembly, ID, UP, connectors, move, spin


def build():
    model = Assembly('Town hall')
    placed = []

    def seat(part, color, xyz, orient=ID):
        """Seat a part by an exact stud connection at the planned position."""
        pose = move(*xyz) @ orient
        for i, hole in enumerate(connectors(part, 'hole')):
            point = pose(hole.at)
            for support in placed:
                for kind in ('stud', 'open'):
                    for stud in getattr(support, kind):
                        if sum((a-b)**2 for a,b in zip(point, stud.at)) < 1e-8:
                            result = model.attach(part, to=stud, by=('hole', i),
                                                  orient=orient, color=color)
                            placed.append(result)
                            return result
        raise ValueError(f'No support for {part} at {xyz}')

    # A compact white foundation is tied together by the portico.
    quarter = spin(UP, 90)
    for x in (-20, 20):
        placed.append(model.add('3021', pose=move(x, -8, 0) @ quarter, color='white'))
    # Two storeys, with an open upper central bay and a columned portico.
    for x in (-20, 20):
        seat('3003', 'tan', (x, -32, 10))
    for x in (-30, 30):
        seat('3004', 'tan', (x, -56, 10), quarter)
    seat('15332', 'white', (0, -56, -20))
    for x in (-20, 20):
        seat('3021', 'white', (x, -64, 0), quarter)
    # A narrow green roof frames the original clock and domed tower.
    for x in (-30, 30):
        for z in (-20, 20):
            seat('54200', 'sand green', (x, -64, z), spin(UP, -90 if x < 0 else 90))
    seat('3022', 'tan', (0, -72, 10))
    seat('3022', 'tan', (0, -80, 10))
    clock_brick = seat('11211', 'tan', (0, -104, 0))
    seat('3004', 'tan', (0, -104, 20))
    seat('30367b', 'light bluish grey', (0, -128, 10))
    model.attach('4150p03', to=clock_brick.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
