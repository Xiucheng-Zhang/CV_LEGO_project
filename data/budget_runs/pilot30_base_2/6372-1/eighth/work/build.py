"""A compact town house, retaining the original roof, glazing and parasol."""
from brickagent import Assembly, ID, UP, connectors, spin


def build():
    model = Assembly('Town house — 28 pieces')
    base = model.add('3857', color='green')

    def seated(stem, color, x, z, supports, orient=ID):
        """Seat a part at the requested horizontal position on real studs."""
        if not isinstance(supports, (list, tuple)):
            supports = [supports]
        for kind in ('hole', 'tube'):
            for i, source in enumerate(connectors(stem, kind)):
                sx, _, sz = orient(source.at)
                for support in supports:
                    for target_kind in ('stud', 'open'):
                        for target in getattr(support, target_kind):
                            tx, _, tz = target.at
                            if abs(tx - (x + sx)) < .01 and abs(tz - (z + sz)) < .01:
                                return model.attach(stem, color=color, to=target,
                                                    by=(kind, i), orient=orient)
        raise ValueError('No supporting stud for ' + stem)

    # The two large panes make the full-height yellow front wall.
    front = [seated('4347c01', 'yellow', x, 10, base) for x in (-40, 40)]
    sides = []
    for x in (-90, 90):
        support = base
        for level in range(5):
            stem, depth = ('3008', 80) if level < 2 else ('3009', 60)
            support = seated(stem, 'blue', x, depth, support, spin(UP, 90))
        sides.append(support)
    floor = seated('3028', 'blue', 0, 60, front + sides)

    # A projecting red eave frames the recessed upper-storey windows.
    eaves = [seated('3297', 'red', x, 10, floor) for x in (-40, 40)]
    upstairs = [seated('3081bc01', 'yellow', x, 10, eaves) for x in (-20, 20)]
    course = upstairs
    for z in (50, 90):
        course = [seated('3297', 'red', x, z, course) for x in (-40, 40)]
    chimney = seated('3003', 'red', 60, 100, course)
    seated('3062b', 'black', 70, 90, chimney)

    # Flat-roofed entrance wing and the striped garden parasol.
    door = seated('3861c', 'yellow', -150, 10, base, spin(UP, 90))
    seated('3033', 'red', -220, 60, door)
    pole = seated('3957a', 'light grey', 250, 90, base)
    model.attach('3960p04', color='white', to=pole.bar[0],
                 by=('cross', 0), orient=ID, slide=40)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
