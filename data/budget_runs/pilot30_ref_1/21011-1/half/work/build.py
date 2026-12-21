"""A reduced Brandenburg Gate, using only the original set's inventory."""
from brickagent import Assembly, Pose, move, spin, UP


def build():
    model = Assembly('Brandenburg Gate - reduced')

    def put(stem, color, x, y, z, angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # A tied, two-layer display base. The broad grey plates bridge the seams.
    for x in (-120, 120):
        for z in (-80, 80):
            put('2445', 'black', x, 0, z)
    for x, stem in [(-200, '3033'), (-100, '3030'), (0, '3033'),
                    (100, '3030'), (200, '3033')]:
        put(stem, 'dark bluish grey', x, -8, 0, 90)
    put('4162p07', 'black', 0, -16, -90)

    # Six column lines retain the original spacing and wider central opening.
    # Round front columns and tall rear piers replace the filled double colonnade.
    for x in (-110, -70, -30, 30, 70, 110):
        put('3710', 'light bluish grey', x, -16, 40, 90)
        for y in (-40, -64, -88, -112):
            put('3062b', 'tan', x, y, 10)
        for y in (-64, -112):
            put('3245a', 'tan', x, y, 60, 90)
    for x in (-60, 60):
        for z in (20, 60):
            put('3795', 'tan', x, -120, z)
    for x in (-90, -30, 30, 90):
        put('3021', 'tan', x, -152, 20)
    # An overlapping attic and projecting cornice retain the stepped silhouette.
    for x in (-80, 0, 80):
        put('3001', 'tan', x, -144, 40)
    for x in (-60, 0, 60):
        put('3069b', 'tan', x, -136, 10)
    for x in (-60, 60):
        put('2456', 'tan', x, -176, 40)

    # The original green roof coping and small quadriga silhouette.
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        put('3069b', 'sand green', x, -184, 40, 90)
    for x in (-30, 30):
        put('3069b', 'sand green', x, -184, 60, 90)
    # Front trim and the concealed plate beneath the attic's rear studs.
    put('3460', 'tan', 0, -152, 50)
    put('3460', 'tan', 0, -128, 10)

    # Twin pavilions: original six-stud facades and narrower rear wings.
    for side in (-1, 1):
        c = side * 180
        for dx in (-40, 0, 40):
            put('3020', 'light bluish grey', c + dx, -16, 40, 90)
        put('3020', 'light bluish grey', c, -16, -40, 90)
        for dx in (-50, 50):
            put('30055', 'tan', c + dx, -64, 40, 90)
        put('30055', 'tan', c, -64, 70)
        for dx in (-10, 10):
            put('30055', 'tan', c + dx, -64, -40, 90)
        for z in (20, 60):
            put('3795', 'tan', c, -72, z)
        put('3795', 'tan', c, -80, 40)
        put('3020', 'tan', c, -72, -40, 90)
        for dx in (-50, -30, -10, 10, 30, 50):
            for z, y, angle in [(10, -72, 0), (30, -80, 0),
                                 (50, -80, 180), (70, -72, 180)]:
                put('54200', 'sand green', c + dx, y, z, angle)
        for z in (-70, -50, -30, -10):
            put('54200', 'sand green', c - 10, -72, z, 90)
            put('54200', 'sand green', c + 10, -72, z, -90)

    # Sculpture retains the original relative poses and overall height.
    sculpture = [
        ('6141', (-30, -176, 30), (0,0,-1,0,1,0,1,0,0)),
        ('6141', (30, -176, 30), (0,0,-1,0,1,0,1,0,0)),
        ('4623', (0, -176, 30), (-1,0,0,0,1,0,0,0,-1)),
        ('4733', (0, -190, 42), (0,0,-1,-1,0,0,0,1,0)),
        ('6141', (0, -208, 52), (0,0,-1,0,1,0,1,0,0)),
        ('6141', (18, -190, 52), (0,-1,0,0,0,-1,1,0,0)),
        ('6141', (-18, -190, 52), (0,1,0,0,0,1,1,0,0)),
        ('4599a', (10, -200, 30), (-1,0,0,0,1,0,0,0,-1)),
        ('4599a', (-10, -200, 30), (-1,0,0,0,1,0,0,0,-1)),
        ('4599a', (-30, -200, 30), (-.965925826,0,-.258819045,0,1,0,.258819045,0,-.965925826)),
        ('4599a', (30, -200, 30), (-.965925826,0,.258819045,0,1,0,-.258819045,0,-.965925826)),
    ]
    for stem, pos, rot in sculpture:
        model.add(stem, color='light bluish grey', pose=Pose(rot=rot, t=(pos[0], pos[1] - 8, pos[2])))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
