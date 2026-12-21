"""A 46-piece interpretation of the Brandenburg Gate."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')
    quarter = spin(UP, 90)

    def add(stem, x, y, z, color='tan', rotation=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rotation)

    # Two broad paving slabs, joined by the original inscribed name tile.
    for x in (-100, 100):
        add('3033', x, 0, 0, 'dark bluish grey')
    add('4162p07', 0, -8, -50, 'black')

    # Six tall piers retain the five open passages of the monument.
    for x in (-110, -70, -30, 30, 70, 110):
        for y in (-48, -96):
            add('3245a', x, y, 20, rotation=quarter)
    for x in (-60, 60):
        for z in (0, 40):
            add('3795', x, -104, z)
    add('2456', -40, -128, 20)
    add('3001', 60, -128, 20)

    # Copper roof, with a tiny grey sculptural group in its centre.
    for x in range(-90, 91, 20):
        if x in (-30, 30):
            add('54200', x, -128, 10, 'sand green')
        elif x != -10:
            add('3069b', x, -136, 20, 'sand green', quarter)
    add('4733', -10, -152, 30, 'light bluish grey')
    add('4599a', -10, -152, 10, 'light bluish grey', spin(UP, 180))

    # Low colonnaded pavilions flank the gate.
    for x in (-160, 160):
        for z in (-10, 10):
            add('30055', x, -48, z)
        add('3020', x, -56, 0)
        for dx in (-30, -10, 10, 30):
            if (x < 0 and dx == 30) or (x > 0 and dx == -30):
                add('54200', x + dx, -56, -10, 'sand green')
            else:
                add('3069b', x + dx, -64, 0, 'sand green', quarter)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
