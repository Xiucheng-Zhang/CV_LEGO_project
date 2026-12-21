from brickagent import Assembly, ID, UP, spin


def build():
    """A fourteen-piece version of the Bricktober Pizza Place."""
    model = Assembly('Mini Pizza Place')
    base = model.add('3036', color='black', pose=spin(UP, 90))

    # Two long masonry walls frame the recessed ground-floor entrance.
    walls = []
    for x in (-50, 50):
        walls.append(model.attach(
            '15533', to=base.stud.near((x, 0, -10)),
            by=('hole', 0), orient=spin(UP, 90), color='medium nougat'))
    floor = model.attach(
        '3795', to=walls[0].stud.near((-50, -24, -10)),
        by=('hole', 0), orient=ID, color='light bluish grey')

    # The original green / white / red / green curved canopy.
    for x, tint in zip((-50, -30, -10, 10),
                       ('green', 'white', 'red', 'green')):
        model.attach('11477', to=floor.stud.near((x, -32, -10)),
                     by=('hole', 0), orient=ID, color=tint)

    # A stepped floor raises the sign clear of the canopy and supports
    # both upper walls at the same height as the central sign brick.
    upper_floor = model.attach(
        '3795', to=floor.stud.near((-50, -32, 10)),
        by=('hole', 0), orient=ID, color='light bluish grey')
    for x in (-50, 50):
        model.attach('98283', to=upper_floor.stud.near((x, -40, 10)),
                     by=('hole', 0), orient=spin(UP, 90),
                     color='medium nougat')
    sign = model.attach(
        '11211', to=upper_floor.stud.near((-30, -40, 10)),
        by=('hole', 0), orient=ID, color='red')
    model.attach('4150p02', to=sign.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90), color='yellow')
    model.attach('3795', to=sign.stud[0], by=('hole', 2),
                 orient=ID, color='light bluish grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
