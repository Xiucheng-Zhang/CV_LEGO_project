"""A compact Brandenburg Gate, using 46 pieces from the original set."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')

    def add(stem, color, x, y, z, rotation=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, rotation))

    # Two paving slabs. The upper gate beam ties the two halves together.
    for x in (-100, 100):
        add('3033', 'dark bluish grey', x, 0, 0)

    # Six double-height piers, with the wider central passage retained.
    for x in (-110, -70, -30, 30, 70, 110):
        lower = add('3245a', 'tan', x, -48, 0, 90)
        model.attach('3245a', to=lower.stud[0], by=('hole', 0),
                     orient=spin(UP, 90), color='tan')

    # Broad cornice below the narrower, stepped attic.
    for x in (-60, 60):
        add('3795', 'tan', x, -104, 0)
    for x in (-40, 40):
        add('3001', 'tan', x, -128, 0)
    add('3795', 'tan', 0, -136, 0)

    # Raised green central roof and lower green end caps.
    for x in (-40, 40):
        for z in (-10, 10):
            add('3069b', 'sand green', x, -144, z)
    for x in (-90, 90):
        add('3069b', 'sand green', x, -112, 0, 90)

    # Small silver quadriga silhouette atop the gate.
    add('4733', 'light bluish grey', -10, -160, 10)
    for x in (-10, 10):
        add('4599a', 'light bluish grey', x, -160, -10, 180)

    # The low side pavilions preserve the original spindled colonnades.
    for x in (-160, 160):
        for z in (-10, 10):
            add('30055', 'tan', x, -48, z)
        add('3020', 'tan', x, -56, 0)
        for dx in (-20, 20):
            add('3069b', 'sand green', x + dx, -64, 10)
        for dx in (-30, -10, 10, 30):
            add('54200', 'sand green', x + dx, -56, -10)

    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
