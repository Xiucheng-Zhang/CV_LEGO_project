"""A compact, 27-piece version of the Bricktober pizza restaurant."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Pizza restaurant')
    base = model.add('3036', color='black', pose=move(-20, 0, -10) @ spin(UP, 90))

    def seat(part, color, support, point, hole=0, orient=ID):
        return model.attach(part, color=color, to=support.stud.near(point),
                            by=('hole', hole), orient=orient)

    # Long masonry side walls carry the first floor and frame the glass entry.
    sides = []
    for x in (-70, 30):
        sides.append(seat('15533', 'medium nougat', base, (x, 0, -20),
                          orient=spin(UP, 90)))
    for x in (-30, -10):
        seat('3005', 'trans clear', base, (x, 0, -20))

    # Two slabs tie the walls together and form the upper-storey floor.
    floor_front = seat('3795', 'light bluish grey', sides[0], (-70, -24, -20))
    floor_back = seat('3795', 'light bluish grey', sides[0], (-70, -24, 20))

    # Front returns and rear corners leave window-sized openings on each side.
    upper = []
    for x in (-70, 30):
        lower = seat('98283', 'medium nougat', floor_front, (x, -32, -20),
                     orient=spin(UP, 90))
        upper.append(seat('98283', 'medium nougat', lower,
                          (x, -56, -20), orient=spin(UP, 90)))
    for x in (-70, 10):
        lower = seat('98283', 'medium nougat', floor_back, (x, -32, 40))
        upper.append(seat('98283', 'medium nougat', lower, (x, -56, 40)))

    facade = seat('98283', 'medium nougat', floor_front, (-30, -32, 0))
    sign = seat('11211', 'red', facade, (-30, -56, 0))
    model.attach('4150p02', color='yellow', to=sign.open[0],
                 by=('hole', 2), orient=spin((1, 0, 0), 90))

    # Grey cornice and flat roof, with the four Italian-colour awning stripes.
    seat('3795', 'light bluish grey', upper[2], (-70, -80, 40), hole=1)
    seat('3666', 'light bluish grey', upper[0], (-70, -80, 0))
    seat('3666', 'light bluish grey', upper[0], (-70, -80, -20))
    for x, color in zip((-50, -30, -10, 10), ('green', 'white', 'red', 'green')):
        seat('11477', color, floor_front, (x, -32, -20))

    pole = model.attach('64644', color='black', to=base.stud.near((-50, 0, -80)),
                        by=('tube', 0), orient=ID)
    model.attach('4740', color='red', to=pole.open[0], by=('tube', 0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
