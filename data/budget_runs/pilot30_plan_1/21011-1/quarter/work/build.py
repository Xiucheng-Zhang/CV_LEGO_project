"""A 91-piece Brandenburg Gate, retaining its five passages and twin pavilions."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')

    def add(part, x, y, z, color, rotation=0):
        return model.add(part, pose=move(x, y, z) @ spin(UP, rotation), color=color)

    def seat(part, support, position, color, rotation=0, hole=0):
        # Choose the receiving stud in world coordinates; attach supplies exact seating.
        candidates = list(support.stud) + list(support.open)
        target = min(candidates, key=lambda c: sum((a-b)**2 for a,b in zip(c.at, position)))
        return model.attach(part, to=target, by=('hole', hole),
                            orient=spin(UP, rotation), color=color)

    # Black foundation and gray paving. The inscription bridges the paving seam.
    for z in (-20, 20):
        add('2445', 0, 8, z, 'black')
    paving = [add('3033', x, 0, 0, 'dark bluish grey') for x in (-100, 100)]
    add('4162p07', 0, -8, -50, 'black')
    for x in (-100, 100):
        add('3069b', x, -8, -50, 'black')

    # Six pairs of round columns, with a wider central opening.
    tops = []
    for x in (-110, -70, -30, 30, 70, 110):
        for z in (-10, 10):
            floor = paving[0 if x < 0 else 1]
            col = model.attach('3062b', to=floor.stud.near((x, 0, z)),
                               by=('tube', 0), orient=ID, color='tan')
            for _ in range(2):
                col = model.attach('3062b', to=col.open[0], by=('tube', 0),
                                   orient=ID, color='tan')
            tops.append(col)

    # A deep cornice and stepped attic. Exact grid placement also joins all supports.
    for x in (-60, 60):
        for z in (-20, 20):
            add('3795', x, -80, z, 'tan')
        add('2456', x, -104, 0, 'tan')
    for x in (-30, 30):
        add('3021', x, -112, 0, 'tan')
    for x in (-100, 100):
        for z in (-10, 10):
            add('3069b', x, -112, z, 'sand green')
    for x in (-60, 60):
        for z in (-10, 10):
            add('3069b', x, -120, z, 'sand green')
    platform = add('3020', 0, -120, 0, 'light bluish grey')
    for x in (-30, -10, 10, 30):
        model.attach('4599a', to=platform.stud.near((x, -120, -10)),
                     by=('tube', 0), orient=spin(UP, 180), color='light bluish grey')
    seat('4733', platform, (-10, -120, 10), 'light bluish grey')

    # Twin pavilions: open colonnades beneath opposing rows of green slopes.
    for x in (-160, 160):
        plinth = add('3020', x, -8, 0, 'light bluish grey')
        floor = model.attach('3020', to=plinth.stud[0], by=('hole', 0),
                             orient=ID, color='tan')
        for z in (-10, 10):
            seat('30055', floor, (x-30, -16, z), 'tan')
        roof = add('3020', x, -72, 0, 'tan')
        for dx in (-30, -10, 10, 30):
            for z in (-10, 10):
                seat('54200', roof, (x+dx, -72, z), 'sand green',
                     rotation=180 if z > 0 else 0)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
