"""A 26-piece repair truck retaining the glazed cab and articulated basket."""
from brickagent import Assembly, ID, UP, connectors, move, spin


def build():
    model = Assembly('Compact repair truck')
    placed = []

    def seated(stem, color, xyz, orient=ID):
        """Attach at the planned grid location using a coincident stud and hole."""
        pose = move(*xyz) @ orient
        for source_kind, target_kinds in [('hole', ('stud', 'open')),
                                           ('stud', ('hole',))]:
            for i, source in enumerate(connectors(stem, source_kind)):
                point = pose(source.at)
                for support in placed:
                    for target_kind in target_kinds:
                        for target in getattr(support, target_kind):
                            if sum((a-b)**2 for a, b in zip(point, target.at)) < 1e-8:
                                item = model.attach(stem, to=target,
                                                    by=(source_kind, i),
                                                    orient=orient, color=color)
                                placed.append(item)
                                return item
        raise ValueError(f'No support for {stem} at {xyz}')

    across = spin(UP, 90)
    base = model.add('3029', color='light bluish grey',
                     pose=move(0, 0, 20) @ across)
    placed.append(base)
    # The brick ties the cab floor to the chassis.
    seated('3002', 'light bluish grey', (0, -24, -70), across)
    seated('3033', 'dark bluish grey', (0, -32, -20), across)

    # Four complete wheel units, seated below the narrow chassis.
    for z in (-80, 80):
        for side in (-1, 1):
            mount = seated('4488', 'black', (20*side, 8, z),
                           ID if side == 1 else spin(UP, 180))
            rim = model.attach('6014a', to=mount.hinge[0],
                               by=('hinge', 0), color='light bluish grey')
            model.attach('6015', to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')

    # The full-width sloping hood supports the windscreen.
    for x in (-40, 0, 40):
        seated('3039', 'yellow', (x, -56, -90))
    seated('4176', 'trans brown', (0, -104, -70))
    seated('52501', 'yellow', (0, -56, -10), across)
    for x in (-50, 50):
        seated('3245a', 'yellow', (x, -104, -20), across)
    seated('52031', 'yellow', (0, -120, -10))

    # The folding boom is secured directly to the raised deck.
    boom = seated('30388', 'light bluish grey', (30, -56, 100), across)
    elbow = model.attach('30386', to=boom.hinge[0], by=('hinge', 1),
                         orient=across @ spin((0, 0, 1), 45),
                         color='light bluish grey')
    model.attach('51858', to=elbow.hinge[0], by=('hinge', 0),
                 orient=spin(UP, 180), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    result = build()
    check(result)
    result.write('model.mpd')
