"""A compact Brandenburg Gate with twelve columns and two open pavilions."""
from brickagent import Assembly, ID, UP, Pose, move, spin, connectors, compatible


def build():
    model = Assembly("Brandenburg Gate — reduced")
    seats = {}

    def key(point):
        return tuple(round(v, 5) for v in point)

    def put(stem, color, x, y, z, angle=0):
        """Seat a planned grid position using a matching existing stud when possible."""
        rotation = spin(UP, angle) if angle else ID
        pose = move(x, y, z) @ rotation
        item = None
        for kind in ('hole', 'tube', 'post'):
            for i, socket in enumerate(connectors(stem, kind)):
                for target in seats.get(key(pose(socket.at)), []):
                    if compatible(target, socket):
                        item = model.attach(stem, to=target, by=(kind, i),
                                            orient=rotation, color=color)
                        break
                if item is not None:
                    break
            if item is not None:
                break
        if item is None:
            item = model.add(stem, pose=pose, color=color)
        for kind in ('stud', 'open'):
            for stud in getattr(item, kind):
                seats.setdefault(key(stud.at), []).append(stud)
        return item

    tan = 'tan'
    gray = 'light bluish grey'
    green = 'sand green'

    # Two layers overlap the seams of the broad display platform.
    for x in (-120, 120):
        for z in (-60, 60):
            put('2445', 'black', x, 0, z)
    for x, stem in ((-200, '3033'), (-100, '3030'), (0, '3033'),
                    (100, '3030'), (200, '3033')):
        put(stem, 'dark bluish grey', x, -8, 0, 90)
    for x in (-160, 160):
        put('4162', 'black', x, -16, -90)
    put('4162p07', 'black', 0, -16, -90)

    # Six passage piers: round columns on both faces, a wall between them.
    column_x = (-110, -70, -30, 30, 70, 110)
    for x in column_x:
        put('3666', gray, x, -16, 0, 90)
        for z in (-30, 30):
            for y in (-40, -64, -88, -112):
                put('3062b', tan, x, y, z)
        for y in (-64, -112):
            put('3245a', tan, x, y, 0, 90)

    # Overhanging entablature, narrower attic, and oxidized copper roof.
    for x in (-60, 60):
        for z in (-20, 20):
            put('3795', tan, x, -120, z)
        put('2456', tan, x, -144, 0)
    # Smooth cornice edges and a stepped, centrally raised attic.
    for z in (-30, 30):
        for x in (-80, 80):
            put('2431', tan, x, -128, z)
        for x in (-20, 20):
            put('3069b', tan, x, -128, z)
    put('3001', tan, 0, -168, 0)
    for x in (-50, 50):
        put('3023b', tan, x, -152, 0, 90)
    platform = put('3020', tan, 0, -176, 0)
    for x in (-110, -90, -70, 70, 90, 110):
        for z in (-10, 10):
            put('54200', green, x, -144, z, 0 if z < 0 else 180)
    for x in (-50, 50):
        for z in (-10, 10):
            put('54200', green, x, -152, z, 0 if z < 0 else 180)
    for x in (-30, 30):
        put('54200', green, x, -176, 10, 180)

    # Each pavilion is an open colonnade with a complete pitched green roof.
    for center in (-180, 180):
        for dx in (-40, 0, 40):
            put('3020', gray, center + dx, -16, 0, 90)
        for z in (-30, 30):
            put('30055', tan, center, -64, z)
        for dx in (-50, 50):
            put('30055', tan, center + dx, -64, 0, 90)
        for z in (-20, 20):
            put('3795', tan, center, -72, z)
        put('3795', tan, center, -80, 0)
        for dx in (-50, -30, -10, 10, 30, 50):
            put('3069b', green, center + dx, -88, 0, 90)
            for z in (-30, 30):
                put('54200', green, center + dx, -72, z, 0 if z < 0 else 180)

    # The four horses and sideways chariot retain the original sculptural idiom.
    for x in (-30, 30):
        put('6141', gray, x, -184, -10)
    bar = put('4623', gray, 0, -184, -10, 180)
    for x in (-30, -10, 10, 30):
        put('4599a', gray, x, -208, -10, 180)
    chariot = model.add('4733', color=gray,
                        pose=Pose((0, 0, -1, -1, 0, 0, 0, 1, 0), (0, -198, 2)))
    model.attach('6141', to=chariot.open[4], by=('tube', 0), color=gray)
    model.attach('6141', to=chariot.open[2], by=('tube', 0), color=gray)
    model.attach('6141', to=chariot.open[3], by=('tube', 0), color=gray)
    return model


if __name__ == '__main__':
    from brickagent import check
    result = build()
    check(result)
    result.write('model.mpd')
