"""A reduced-piece Brandenburg Gate, preserving the paired colonnade."""
from brickagent import Assembly, Pose, move, spin, UP


def build():
    model = Assembly('Brandenburg Gate')

    def add(part, x, y, z, color='tan', angle=0):
        return model.add(part, pose=move(x, y, z) @ spin(UP, angle), color=color)

    # The original interlocked display foundation, without its tiled border.
    for x in (-260, 260):
        add('2445', x, 0, 0, 'black', 90)
    for x in (-120, 120):
        for z in (-100, 0, 100):
            add('2445', x, 0, z, 'black')
    for x in (-200, 0, 200):
        add('3033', x, -8, 0, 'dark bluish grey', 90)
    for x in (-100, 100):
        add('3030', x, -8, 0, 'dark bluish grey', 90)
    add('4162p07', 0, -8, -110, 'black')

    # Six piers and twelve round columns frame the five gate openings.
    for x in (-110, -70, -30, 30, 70, 110):
        add('3666', x, -16, 40, 'light bluish grey', 90)
        for y in (-64, -112):
            add('3245a', x, y, 40, angle=90)
        for z in (10, 70):
            for y in (-40, -64, -88, -112):
                add('3062b', x, y, z)
    for x in (-60, 60):
        for z in (20, 60):
            add('3795', x, -120, z)
    add('3795', 0, -128, 40, 'black')
    for x in (-90, 90):
        add('3021', x, -128, 40)
    for x in (-60, 60):
        add('2456', x, -152, 40)
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        add('3069b', x, -160, 40, 'sand green', 90)
    add('3020', 0, -160, 40)
    for z in (10, 70):
        add('3460', 0, -128, z)

    # The quadriga's bar, wheels, and four horses retain their joint poses.
    sculpture = [
        ('6141', (-30.0, -168.0, 30.0), (0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0)),
        ('6141', (30.0, -168.0, 30.0), (0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0)),
        ('4623', (0.0, -168.0, 30.0), (-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0)),
        ('4733', (0.0, -182.0, 42.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0)),
        ('6141', (0.0, -200.0, 52.0), (0.0, 0.0, -1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0)),
        ('6141', (18.0, -182.0, 52.0), (0.0, -1.0, 0.0, 0.0, 0.0, -1.0, 1.0, 0.0, 0.0)),
        ('6141', (-18.0, -182.0, 52.0), (0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0)),
        ('4599a', (10.0, -192.0, 30.0), (-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0)),
        ('4599a', (-10.0, -192.0, 30.0), (-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0)),
        ('4599a', (-30.0, -192.0, 30.0), (-0.965885549343202, 0.0, -0.258969313954337, 0.0, 1.0, 0.0, 0.258969313954337, 0.0, -0.965885549343202)),
        ('4599a', (30.0, -192.0, 30.0), (-0.965885549343202, 0.0, 0.258969313954337, 0.0, 1.0, 0.0, -0.258969313954337, 0.0, -0.965885549343202)),
    ]
    for stem, xyz, rotation in sculpture:
        model.add(stem, color='light bluish grey', pose=Pose(rotation, xyz))

    # Two compact pavilion roofs: full pitched profiles over open colonnades.
    for x in (-180, 180):
        for xx in (x-40, x, x+40):
            add('3020', xx, -16, 0, 'light bluish grey', 90)
        for z in (-30, 30):
            add('30055', x, -64, z)
        for xx in (x-50, x+50):
            add('30055', xx, -64, 0, angle=90)
        for z in (-20, 20):
            add('3795', x, -72, z)
        add('3795', x, -80, 0)
        for xx in range(x-50, x+51, 20):
            for z, y, angle in ((-30, -72, 0), (-10, -80, 0), (10, -80, 180), (30, -72, 180)):
                add('54200', xx, y, z, 'sand green', angle)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
