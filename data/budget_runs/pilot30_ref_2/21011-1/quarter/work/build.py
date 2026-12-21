"""A compact, inventory-only interpretation of the Brandenburg Gate."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # Broad pavement, tied together underneath with long perimeter plates.
    for x in (-120, 120):
        for z in (-100, 100):
            put('2445', 'black', x, 0, z)
    for x in (-260, 260):
        put('2445', 'black', x, 0, 0, 90)
    for x, part in [(-200, '3033'), (-100, '3030'), (0, '3033'),
                    (100, '3030'), (200, '3033')]:
        put(part, 'dark bluish grey', x, -8, 0, 90)

    # Six piers and five open passages, including the wider central passage.
    for x in (-110, -70, -30, 30, 70, 110):
        lower = put('3245a', 'tan', x, -56, 40, 90)
        model.attach('3245a', to=lower.stud[0], by=('hole', 0),
                     orient=spin(UP, 90), color='tan')

    # Continuous architrave, projecting cornice, and upper attic.
    for x in (-60, 60):
        put('2456', 'tan', x, -128, 40)
        for z in (20, 60):
            put('3795', 'tan', x, -136, z)
    for x in (-80, 0, 80):
        put('3001', 'tan', x, -160, 40)
    for x in (-110, -90, -70, 70, 90, 110):
        put('3069b', 'sand green', x, -168, 40, 90)
    for x in (-50, 50):
        for z, turn in ((30, 0), (50, 180)):
            put('54200', 'sand green', x, -160, z, turn)
    plinth = put('3020', 'light bluish grey', 0, -168, 40)

    # Low colonnaded pavilions with green pitched roofs.
    for cx in (-180, 180):
        for x in (cx - 50, cx + 50):
            put('30055', 'tan', x, -56, 40, 90)
        put('30055', 'tan', cx, -56, 70)
        for z in (20, 60):
            put('3795', 'tan', cx, -64, z)
        for x in range(cx - 50, cx + 51, 20):
            put('54200', 'sand green', x, -64, 10)
            put('54200', 'sand green', x, -64, 50, 180)
        # One concealed strip raises the tiled ridge to the slope crests.
        put('3666', 'light bluish grey', cx, -72, 30)
        for x in (cx - 40, cx, cx + 40):
            put('3069b', 'sand green', x, -80, 30)

    # Four abstract horses and the central chariot on the attic.
    for x in (-30, -10, 10, 30):
        model.attach('4599a', to=plinth.stud.near((x, -168, 30)),
                     by=('tube', 0), orient=spin(UP, 180),
                     color='light bluish grey')
    chariot = model.attach('4733', to=plinth.stud.near((10, -168, 50)),
                 by=('hole', 0), orient=ID, color='light bluish grey')
    model.attach('6141', to=chariot.open[0], by=('tube', 0),
                 orient=ID, color='light bluish grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
