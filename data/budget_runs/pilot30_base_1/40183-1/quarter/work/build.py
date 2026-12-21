"""A compact, 38-piece Bricktober town hall."""
from brickagent import Assembly, UP, Pose, connectors, move, spin


def build():
    model = Assembly('Compact Town Hall')
    placed = []

    def seat(part, color, x, y, z, angle=0):
        orient = spin(UP, angle)
        pose = move(x, y, z) @ orient
        for kind in ('hole', 'tube'):
            for index, hole in enumerate(connectors(part, kind)):
                target = pose(hole.at)
                for support in placed:
                    for stud in list(support.stud) + list(support.open):
                        if sum((a-b)**2 for a, b in zip(target, stud.at)) < 1e-8:
                            result = model.attach(part, to=stud, by=(kind, index),
                                                  orient=orient, color=color)
                            placed.append(result)
                            return result
        raise ValueError(f'No support for {part} at {(x,y,z)}')

    base = model.add('3036', color='black', pose=spin(UP, 90))
    placed.append(base)
    # Grey plinth supports the compact four-stud-wide facade.
    for x in (-30, 30):
        seat('3622', 'light bluish grey', x, -24, 30, 90)
    # Ground-floor glazing and solid rear walls.
    for x in (-20, 20):
        seat('3003', 'tan', x, -48, 40)
        seat('3065', 'trans clear', x, -48, 10)
        seat('3021', 'white', x, -56, 30, 90)
    # Upper floor: side piers, rear wall, and glazed facade.
    for x in (-20, 20):
        seat('3004', 'tan', x, -80, 50)
        seat('3065', 'trans clear', x, -80, 10)
    for x in (-30, 30):
        seat('3005', 'tan', x, -80, 30)
    for x in (-20, 20):
        seat('3021', 'white', x, -88, 30, 90)
    # Green roof skirts the central clock tower.
    for x in (-30, 30):
        for z in (10, 30, 50):
            seat('54200', 'sand green', x, -88, z, -90 if x < 0 else 90)
    for z in (10, 30):
        seat('3004', 'tan', 0, -112, z)
    holder = seat('11211', 'tan', 0, -136, 10)
    for x in (-10, 10):
        seat('3005', 'tan', x, -136, 30)
    seat('30367b', 'light bluish grey', 0, -160, 20)
    model.attach('4150p03', to=holder.open[0], by=('hole', 0),
                 orient=Pose((0,0,1, 1,0,0, 0,1,0)), color='white')
    # Front path and the original black street lamp.
    seat('3023b', 'green', -40, -8, -70)
    seat('64644', 'black', -50, -48, -70)
    seat('3021', 'tan', 0, -8, -50, 90)
    # The spindled white portico recreates the hall's columned entrance.
    seat('15332', 'white', 0, -48, -10)
    for x in (-20, 20):
        seat('32028', 'white', x, -56, -10)
    for x in (-30, 30):
        seat('54200', 'sand green', x, -56, -10, -90 if x < 0 else 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
