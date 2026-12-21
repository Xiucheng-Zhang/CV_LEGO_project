from brickagent import Assembly, ID, UP, move, spin


def build():
    """A fourteen-piece pizza shop retaining the masonry and Italian awning."""
    model = Assembly('Pizza place')
    model.add('3036', pose=move(-20, 0, -10) @ spin(UP, 90), color='black')

    # Masonry piers leave an open shopfront and a rear window.
    model.add('15533', pose=move(-20, -24, 40), color='medium nougat')
    for x in (-70, 30):
        lower = model.add('98283', pose=move(x, -24, 10) @ spin(UP, 90), color='medium nougat')
        model.attach('98283', to=lower.stud[0], by=('hole', 0), orient=spin(UP, 90), color='medium nougat')

    # The two crosspieces tie both piers into the roof and canopy.
    model.add('3795', pose=move(-20, -56, 30), color='light bluish grey')
    beam = model.add('3666', pose=move(-20, -56, 0), color='light bluish grey')
    for x, color in zip((-70, -50, -30, -10), ('green', 'white', 'red', 'green')):
        model.attach('11477', to=beam.stud.near((x, -56, 0)), by=('hole', 0), orient=ID, color=color)

    sign = model.add('11211', pose=move(-40, -80, 40), color='red')
    model.attach('4150p02', to=sign.open[0], by=('hole', 0), orient=spin((1, 0, 0), 90), color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
