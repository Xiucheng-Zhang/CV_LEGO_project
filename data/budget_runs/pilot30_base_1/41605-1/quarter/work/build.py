from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('Thanos compact')
    def add(part, color, xyz, orient=None):
        pose = move(*xyz)
        if orient is not None:
            pose = pose @ orient
        return model.add(part, color=color, pose=pose)

    # Broad display stand and compact blue armored body.
    add('3958', 'black', (0, -16, 0))
    add('3020', 'black', (0, -72, 0))
    add('3010py0', 'dark blue', (0, -64, -30))
    add('3010', 'dark blue', (0, -40, -30))
    left = add('11211', 'red', (-30, -64, 0), spin(UP, -90))
    right = add('11211', 'red', (30, -64, 0), spin(UP, 90))
    add('3010', 'dark blue', (0, -40, 10))
    add('22885', 'light bluish grey', (0, -112, -10))

    # Four hidden side-stud bricks support the thin, oversized head.
    add('22885', 'light bluish grey', (0, -152, -10))
    add('22885', 'light bluish grey', (0, -152, 10), spin(UP, 180))
    add('22885', 'light bluish grey', (-30, -152, 0), spin(UP, -90))
    add('22885', 'light bluish grey', (30, -152, 0), spin(UP, 90))
    add('3020', 'medium lavender', (0, -160, 0))

    # Front panels: upright plates carry the smooth forehead, eyes and chin.
    front = spin((1, 0, 0), 90)
    upright_front = front @ spin(UP, 90)
    add('3020', 'medium lavender', (-20, -112, -28), upright_front)
    add('3020', 'medium lavender', (20, -112, -28), upright_front)
    add('87079', 'medium lavender', (0, -132, -36), front)
    eyes = add('92593', 'medium lavender', (0, -102, -36), front)
    add('2431pzi', 'medium lavender', (0, -82, -36), front)
    for stud in eyes.stud:
        model.attach('98138pz0', color='black', to=stud, by=('tube', 0))

    # Tall side and rear skins enclose the head with four large tiles.
    add('87079', 'medium lavender', (-48, -112, 0), spin((0, 0, 1), -90))
    add('87079', 'medium lavender', (48, -112, 0), spin((0, 0, 1), 90))
    back = spin((1, 0, 0), -90) @ spin(UP, 90)
    add('87079', 'medium lavender', (-20, -112, 28), back)
    add('87079', 'medium lavender', (20, -112, 28), back)

    # One lavender hand and the signature gold Infinity Gauntlet.
    model.attach('3068b', color='medium lavender', to=left.open[0], by=('hole', 3), orient=spin((0, 0, 1), -90))
    gauntlet = model.attach('3022', color='pearl gold', to=right.open[0], by=('hole', 0), orient=spin((0, 0, 1), 90))
    model.attach('3069bpzj', color='pearl gold', to=gauntlet.stud[0], by=('hole', 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
