"""A compact Brandenburg Gate retaining its six column pairs and copper roofs."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced edition')

    def put(stem, color, x, y, z, angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Four long underside ties bind all five pavement slabs together.
    for x in (-120, 120):
        for z in (-80, 80):
            put('2445', 'black', x, 0, z)
    for x in (-200, 0, 200):
        put('3033', 'dark bluish grey', x, -8, 0, 90)
    for x in (-100, 100):
        put('3030', 'dark bluish grey', x, -8, 0, 90)
    put('4162p07', 'black', 0, -16, -90)

    # Six deep piers, each with a round column on both elevations.
    for x in (-110, -70, -30, 30, 70, 110):
        put('3666', 'light bluish grey', x, -16, 40, 90)
        for y in (-64, -112):
            put('3245a', 'tan', x, y, 40, 90)
        for z in (10, 70):
            for y in (-40, -64, -88, -112):
                put('3062b', 'tan', x, y, z)

    # A broad cornice and solid attic replace the many tiny trim pieces.
    for x in (-60, 60):
        for z in (20, 60):
            put('3795', 'tan', x, -120, z)
        put('2456', 'tan', x, -144, 40)
    for z in (10, 70):
        for x in (-80, 80):
            put('2431', 'tan', x, -128, z)
        for x in (-20, 20):
            put('3069b', 'tan', x, -128, z)
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        put('3069b', 'sand green', x, -152, 40, 90)
    for z in (20, 60):
        put('3001', 'tan', 0, -168, z)
    for x in (-30, 30):
        put('3069b', 'sand green', x, -176, 60, 90)

    # The original miniature quadriga, raised over the central opening.
    # Its sideways SNOT and bar connections are retained exactly.
    for line in _QUADRIGA.splitlines():
        fields = line.split()
        if not fields:
            continue
        xyz = [float(v) for v in fields[2:5]]
        xyz[1] += 8
        model.add(fields[14], color=int(fields[1]),
                  pose=Pose(t=tuple(xyz), rot=tuple(float(v) for v in fields[5:14])))

    # Shallow colonnaded pavilions with complete, pitched sand-green roofs.
    for cx in (-180, 180):
        for dx in (-40, 0, 40):
            put('3020', 'light bluish grey', cx + dx, -16, 40, 90)
        for dx in (-50, 50):
            put('30055', 'tan', cx + dx, -64, 40, 90)
        for z in (10, 70):
            put('30055', 'tan', cx, -64, z)
        for z in (20, 60):
            put('3795', 'tan', cx, -72, z)
        put('3795', 'tan', cx, -80, 40)
        for dx in (-50, -30, -10, 10, 30, 50):
            for z, y, angle in ((10, -72, 0), (30, -80, 0),
                                (50, -80, 180), (70, -72, 180)):
                put('54200', 'sand green', cx + dx, y, z, angle)
    return model


_QUADRIGA = '''\
1 71 -30 -184 30 0 0 -1 0 1 0 1 0 0 6141
1 71 30 -184 30 0 0 -1 0 1 0 1 0 0 6141
1 71 0 -184 30 -1 0 0 0 1 0 0 0 -1 4623
1 71 0 -198 42 0 0 -1 -1 0 0 0 1 0 4733
1 71 0 -216 52 0 0 -1 0 1 0 1 0 0 6141
1 71 18 -198 52 0 -1 0 0 0 -1 1 0 0 6141
1 71 -18 -198 52 0 1 0 0 0 1 1 0 0 6141
1 71 10 -208 30 -1 0 0 0 1 0 0 0 -1 4599a
1 71 -10 -208 30 -1 0 0 0 1 0 0 0 -1 4599a
1 71 -30 -208 30 -0.965885549343202 0 -0.258969313954337 0 1 0 0.258969313954337 0 -0.965885549343202 4599a
1 71 30 -208 30 -0.965885549343202 0 0.258969313954337 0 1 0 -0.258969313954337 0 -0.965885549343202 4599a
'''


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
