"""A compact Brandenburg Gate, retaining six piers and paired pavilions."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')
    def put(part, x, y, z, color='tan', turn=0):
        return model.add(part, pose=move(x, y, z) @ spin(UP, turn), color=color)

    # Two foundation strips tie the two broad paving slabs together.
    for x, z in ((-80, -20), (80, 20)):
        put('2445', x, 8, z, 'black')
    for x in (-100, 100):
        put('3033', x, 0, 0, 'dark bluish grey')
    put('4162p07', 0, -8, -50, 'black')

    # Six deep piers leave the five characteristic open passages.
    for x in (-110, -70, -30, 30, 70, 110):
        lower = put('3245a', x, -48, 20, turn=90)
        model.attach('3245a', to=lower.stud[0], by=('hole', 0),
                     orient=spin(UP, 90), color='tan')
    for x in (-60, 60):
        put('3795', x, -104, 20)
    for x in (-40, 40):
        put('3001', x, -128, 20)
    for x in (-80, -40, 0, 40, 80):
        put('3069b', x, -136, 10, 'sand green')
    put('3020', 0, -136, 40)

    # A small gray quadriga silhouette above the central attic.
    put('4733', 10, -160, 50, 'light bluish grey')
    for x in (-30, -10, 10, 30):
        put('4599a', x, -160, 30, 'light bluish grey', 180)

    # Open-sided low pavilions, capped by continuous green roofs.
    for x in (-160, 160):
        for z in (-10, 10):
            put('30055', x, -48, z)
        put('3020', x, -56, 0)
        for dx in (-20, 20):
            for z in (-10, 10):
                put('3069b', x + dx, -64, z, 'sand green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
