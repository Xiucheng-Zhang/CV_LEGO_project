"""Reduced Brandenburg Gate, using only the original set's inventory."""
from brickagent import Assembly, Pose, move, spin, UP


def build():
    model = Assembly('Brandenburg Gate - reduced')

    def add(part, color, x, y, z, angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Broad display plinth: original footprint, with fewer surface details.
    for x in (-260, 260):
        add('2445', 'black', x, 0, 0, 90)
    for x in (-120, 120):
        for z in (-100, 100):
            add('2445', 'black', x, 0, z)
    for x in (-200, 0, 200):
        add('3033', 'dark bluish grey', x, -8, 0, 90)
    for x in (-100, 100):
        add('3030', 'dark bluish grey', x, -8, 0, 90)
    add('4162p07', 'black', 0, -8, -110)
    add('4162', 'black', 0, -8, 110)

    # Six piers frame five passages, with round columns on the front.
    for x in (-110, -70, -30, 30, 70, 110):
        add('3666', 'light bluish grey', x, -16, 40, 90)
        add('3710', 'light bluish grey', x, -24, 40, 90)
        for y in (-72, -120):
            add('3245a', 'tan', x, y, 40, 90)
        for y in (-48, -72, -96, -120):
            add('3062b', 'tan', x, y, 10)

    # Continuous entablature and a compact green-topped attic.
    for x in (-60, 60):
        for z in (20, 60):
            add('3795', 'tan', x, -128, z)
    add('3795', 'black', 0, -136, 40)
    for x in (-90, 90):
        add('3021', 'tan', x, -136, 40)
    for x in (-60, 60):
        add('2456', 'tan', x, -160, 40)
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        add('3069b', 'sand green', x, -168, 40, 90)
    for x in (-30, 30):
        add('3069b', 'sand green', x, -168, 60, 90)

    # A shallow frieze conceals the central structural plate.
    for z in (10, 70):
        add('3460', 'tan', 0, -136, z)
        for x in (-100, 100):
            add('3069b', 'tan', x, -136, z)

    # The small quadriga uses the sculpture's original relative placements.
    add('4623', 'light bluish grey', 0, -168, 30, 180)
    for x in (-30, 30):
        add('6141', 'light bluish grey', x, -168, 30)
    model.add('4733', color='light bluish grey',
              pose=Pose((0,0,-1, -1,0,0, 0,1,0), (0,-182,42)))
    add('6141', 'light bluish grey', 0, -200, 52)
    model.add('6141', color='light bluish grey',
              pose=Pose((0,-1,0, 0,0,-1, 1,0,0), (18,-182,52)))
    model.add('6141', color='light bluish grey',
              pose=Pose((0,1,0, 0,0,1, 1,0,0), (-18,-182,52)))
    for x in (-30, -10, 10, 30):
        add('4599a', 'light bluish grey', x, -192, 30,
            195 if x == -30 else 165 if x == 30 else 180)

    # Slimmer side pavilions retain the original depth and pitched green roofs.
    for x in (-180, 180):
        for dx in (-30, 30):
            for z in (-40, 40):
                add('30055', 'tan', x + dx, -56, z, 90)
        for z in (-60, -20):
            add('3020', 'tan', x, -64, z)
        for z in (20, 60):
            add('3795', 'tan', x, -64, z)
        add('3795', 'tan', x, -72, 20, 90)
        add('3022', 'dark bluish grey', x, -72, -60)
        for z in range(-70, 80, 20):
            add('54200', 'sand green', x - 30, -64, z, -90)
            add('54200', 'sand green', x + 30, -64, z, 90)
            add('54200', 'sand green', x - 10, -72, z, -90)
            add('54200', 'sand green', x + 10, -72, z, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
