"""A 27-piece micro pizza restaurant, using only the original inventory."""
from brickagent import Assembly, ID, UP, connectors, spin


def build():
    model = Assembly('Pizza Place')
    base = model.add('3036', color='black', pose=spin(UP, 90))

    def seat(stem, support, x, z, color, angle=0, hole=0):
        orient = spin(UP, angle)
        offset = orient(connectors(stem, 'hole')[hole].at)
        target = support.stud.near((x + offset[0], support.stud[0].at[1], z + offset[2]))
        assert abs(target.at[0] - x - offset[0]) < .001
        assert abs(target.at[2] - z - offset[2]) < .001
        return model.attach(stem, to=target, by=('hole', hole), orient=orient, color=color)

    # Three-stud-deep building: masonry corners and a glazed storefront.
    sides = [seat('98283', base, x, 0, 'medium nougat', 90) for x in (-50, 50)]
    back = seat('15533', base, 0, 30, 'medium nougat', 180)
    for x in (-10, 10):
        seat('3005', base, x, -10, 'trans clear')

    floor = seat('3795', sides[0], 0, 0, 'light bluish grey')
    rear_band = seat('3666', back, 0, 30, 'light bluish grey', hole=1)

    # A taller upper storey, with open rear windows and a central sign.
    upper_sides = [seat('98283', floor, x, 0, 'medium nougat', 90) for x in (-50, 50)]
    seat('15533', rear_band, 0, 30, 'medium nougat', 180)
    facade = [seat('98283', floor, x, 10, 'medium nougat') for x in (-20, 20)]
    top_sides = [seat('98283', s, x, 0, 'medium nougat', 90) for s, x in zip(upper_sides, (-50, 50))]
    sign = seat('11211', facade[0], 0, 10, 'red')
    seat('3795', top_sides[0], 0, 20, 'light bluish grey')
    seat('11477', top_sides[0], -40, -10, 'white', -90, hole=1)
    seat('11477', top_sides[1], 40, -10, 'white', 90, hole=1)

    # The Italian-color curved awning cantilevers from the floor band.
    for x, color in zip((-30, -10, 10, 30), ('green', 'white', 'red', 'green')):
        seat('11477', floor, x, -20, color)

    model.attach('4150p02', to=sign.open[0], by=('hole', 7),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='yellow')

    patio = seat('3795', base, 0, -60, 'light bluish grey')
    post = model.attach('64644', to=patio.stud.near((-30, -8, -70)),
                        by=('tube', 0), orient=ID, color='black')
    model.attach('4740', to=post.open[0], by=('tube', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
