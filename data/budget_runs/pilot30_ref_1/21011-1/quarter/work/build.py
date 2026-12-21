"""A 91-piece Brandenburg Gate, using the original set's inventory."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')

    def put(part, color, x, y, z, angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Four long foundation straps join the five large paving slabs.
    for x in (-120, 120):
        for z in (-100, 100):
            put('2445', 'black', x, 0, z)
    for x in (-200, 0, 200):
        put('3033', 'dark bluish grey', x, -8, 0, 90)
    for x in (-100, 100):
        put('3030', 'dark bluish grey', x, -8, 0, 90)

    # Six piers retain all five openings, including the wider central passage.
    for x in (-110, -70, -30, 30, 70, 110):
        for y in (-56, -104):
            put('3245a', 'tan', x, y, 40, 90)
    for x in (-60, 60):
        put('3795', 'tan', x, -112, 40)
        put('2456', 'tan', x, -136, 40)
    # A projecting four-stud-deep cornice separates the two attic courses.
    for x in (-60, 60):
        for z in (20, 60):
            put('3795', 'tan', x, -144, z)
    for x in (-80, 0, 80):
        put('3001', 'tan', x, -168, 40)

    # Patinated copper roof, leaving exposed studs for the quadriga.
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        put('3069b', 'sand green', x, -176, 40, 90)
    for x in (-30, 30):
        put('3069b', 'sand green', x, -176, 60, 90)

    # The original miniature sculpture, lowered with the simplified entablature.
    for x in (-30, 30):
        put('6141', 'light bluish grey', x, -176, 30)
    put('4623', 'light bluish grey', 0, -176, 30, 180)
    # This sideways SNOT brick forms the chariot and carries the driver’s round cap.
    model.add('4733', color='light bluish grey',
              pose=Pose((0, 0, -1, -1, 0, 0, 0, 1, 0), (0, -190, 42)))
    put('6141', 'light bluish grey', 0, -208, 52, 90)
    for x, angle in ((-30, 165), (-10, 180), (10, 180), (30, 195)):
        put('4599a', 'light bluish grey', x, -200, 30, angle)

    # Compact side pavilions: spindled facades and two-tier pitched green roofs.
    for x in (-180, 180):
        for z in (10, 70):
            put('30055', 'tan', x, -56, z)
        for z in (20, 60):
            put('3020', 'tan', x, -64, z)
        put('3020', 'light bluish grey', x, -72, 40)
        for dx in (-30, -10, 10, 30):
            for z, y, angle in ((10, -64, 0), (30, -72, 0),
                                (50, -72, 180), (70, -64, 180)):
                if z == 70 and dx in (-10, 10):
                    continue
                put('54200', 'sand green', x + dx, y, z, angle)
        put('3069b', 'sand green', x, -72, 70)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
