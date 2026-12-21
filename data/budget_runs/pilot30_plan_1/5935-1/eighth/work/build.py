"""A 24-piece twin-propeller flying boat, using the original inventory."""
from brickagent import Assembly, ID, move, spin, connectors


def build():
    model = Assembly('Island Hopper — reduced')
    vertical = (0, 1, 0)

    def put(stem, color, xyz, rotation=0):
        """Attach at the planned grid position, including underside attachments."""
        orient = spin(vertical, rotation) if rotation else ID
        pose = move(*xyz) @ orient
        for source_kind, target_kinds in (
            ('hole', ('stud', 'open')),
            ('stud', ('hole',)),
            ('open', ('hole',)),
        ):
            for index, source in enumerate(connectors(stem, source_kind)):
                position = tuple(
                    xyz[row] + sum(orient.rot[3 * row + col] * source.at[col]
                                   for col in range(3))
                    for row in range(3)
                )
                for existing in model.children:
                    for target_kind in target_kinds:
                        for target in getattr(existing, target_kind):
                            if all(abs(a - b) < 1e-6
                                   for a, b in zip(position, target.at)):
                                return model.attach(
                                    stem, color=color, to=target,
                                    by=(source_kind, index), orient=orient,
                                )
        # The boat ends are joined by the deck plates added afterward.
        return model.add(stem, color=color, pose=pose)

    # Boat hull, foredeck, and cockpit.
    put('3032', 'black', (0, -24, 0))
    put('2626', 'white', (0, -24, -100))
    put('2626', 'white', (0, -24, 100), 180)
    put('3795', 'red', (-20, -32, 0), 90)
    put('3795', 'red', (20, -32, 0), 90)
    put('6564', 'red', (-20, -48, -90))
    put('6565', 'red', (20, -48, -90))
    put('2437', 'trans brown', (0, -64, -30))
    put('3010', 'red', (0, -56, 10))
    put('3002', 'red', (0, -56, 50), 90)
    put('30355', 'light grey', (-120, -64, 60), 90)
    put('30356', 'light grey', (120, -64, 60), -90)
    put('3031', 'light grey', (0, -72, 0))
    put('4856', 'red', (0, -56, 130))
    # Red engine shelves keep the propeller discs clear of the swept wings.
    for x in (-140, 140):
        put('3795', 'red', (x, -72, 0), 90)
        engine = put('2458', 'dark grey', (x, -96, -50))
        model.attach('30332', color='brown', to=engine.pin[0], by=('socket', 0), orient=spin((0, 0, 1), 180))
    # Low, narrow rear spine and a smaller cruciform tail.
    for x in (-10, 10):
        put('3008', 'white', (x, -88, 140), 90)
    put('3032', 'light grey', (0, -96, 200))
    put('6239', 'black', (0, -104, 190))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
