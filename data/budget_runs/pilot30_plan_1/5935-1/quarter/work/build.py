"""A compact twin-engine Island Hopper using only the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Island Hopper — reduced')
    placed = []

    def put(stem, color, x, y, z, turn=0):
        """Seat exact grid placements through an available stud connection."""
        rotation = spin(UP, turn) if turn else ID
        pose = move(x, y, z) @ rotation
        probe = Assembly('placement probe').add(stem, color=color, pose=pose)
        for source_kind, target_kind in [('hole', 'stud'), ('hole', 'open'),
                                         ('stud', 'hole'), ('open', 'hole')]:
            for i, source in enumerate(getattr(probe, source_kind)):
                for old in placed:
                    for target in getattr(old, target_kind):
                        if sum((a-b)**2 for a,b in zip(source.at, target.at)) < 1e-8:
                            result = model.attach(stem, color=color, to=target,
                                                  by=(source_kind, i), orient=rotation)
                            placed.append(result)
                            return result
        result = model.add(stem, color=color, pose=pose)
        placed.append(result)
        return result

    # White boat ends and longitudinal hull stringers.
    put('2626', 'white', 0, 0, -100)
    put('2626', 'white', 0, 0, 100, 180)
    for x in [-30, 30]:
        put('3008', 'white', x, -24, 0, 90)
    put('3032', 'black', 0, -32, 0)
    for z in [-60, 60]:
        put('3795', 'red', 0, -32, z)
    for x in [-30, 30]:
        put('3010', 'red', x, -56, 0, 90)
    put('6564', 'red', -20, -24, -130)
    put('6565', 'red', 20, -24, -130)
    put('3010', 'red', 0, -24, -90)
    put('2437', 'trans brown', 0, -56, -110)
    put('4213', 'light grey', 0, -64, -80)

    # A transverse spar seats both wings beside the cabin roof.
    put('3031', 'light grey', 0, -64, 0)
    put('3008', 'white', 0, -56, 50)
    put('30355', 'light grey', -180, -64, 0, -90)
    put('30356', 'light grey', 180, -64, 0, 90)

    # Engines: red nacelles bridge forward from the wing leading edges.
    for x in [-140, 140]:
        put('3795', 'red', x, -72, -20, 90)
        mount = put('2458', 'dark grey', x, -96, -70)
        put('6564' if x < 0 else '6565', 'red', x, -96, -30)
        put('3795', 'red', x, -104, -20, 90)
        prop = model.attach('30332', color='brown', to=mount.pin[0],
                            by=('socket', 0), orient=ID, slide=4)
        model.attach('6141', color='light grey', to=prop.hole[0],
                     by=('stud', 0))
        put('2412b', 'brown', x, -112, 10)

    # Tapered aft hull, grey spine, horizontal tail and swept fin.
    put('3023b', 'light grey', 0, -40, 70)
    put('4856', 'red', 0, -64, 110)
    put('3032', 'light grey', 0, -72, 140, 90)
    put('32083', 'light grey', 0, -96, 80)
    put('3002', 'red', 0, -24, 110, 90)
    put('2413', 'light grey', -90, -80, 180, -90)
    put('2413', 'light grey', 90, -80, 180, 90)
    put('6239', 'black', 0, -88, 190)

    # Slim dark float struts, with red decks, white hulls and green soles.
    for x in [-140, 140]:
        put('4864ap01', 'black', x, -56, 10)
        put('3795', 'red', x, -8, 0, 90)
        put('3003', 'white', x, 0, 0)
        put('3020', 'green', x, 24, 0, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
