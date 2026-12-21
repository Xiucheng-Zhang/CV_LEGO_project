from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact Bricktober toy store')
    def add(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    # The original pair of broad foundation plates remains the footprint.
    add('3030', 'black', 10, 0, -30)
    add('3030', 'black', 10, 0, 50)
    turn = spin(UP, 90)

    # A single course of white masonry supports the broad blue roof.
    for x in (-60, 80):
        add('3010', 'white', x, -24, 30, turn)
    add('3010', 'white', -10, -24, 60)
    add('32000', 'white', 50, -24, 60)
    for x in (-30, 50):
        add('3004', 'blue', x, -24, 0)
    for x in (-50, 70):
        add('3001', 'blue', x, -56, 30, turn)
    front = add('30414', 'blue', 10, -56, 0)
    add('30414', 'blue', 10, -56, 60)
    for x in (-30, 50):
        for z in (10, 50):
            add('87079', 'blue', x, -64, z)

    # Projecting yellow portal with a transparent, red-trimmed doorway.
    for x in (-20, 40):
        add('3005', 'yellow', x, -24, -20)
    add('2431', 'yellow', 10, -32, -20)
    door = add('3023b', 'red', 10, -8, -20)
    glass = model.attach('3023b', color='trans clear', to=door.stud[0], by=('hole', 0), orient=ID)
    for x in (-30, 50):
        add('32028', 'red', x, -32, 0, spin(UP, 180))

    model.attach('2431', color='blue', to=front.open[0], by=('hole', 0), orient=spin((1, 0, 0), 90))

    # Trees, planting strips, entrance paving and the original black bollard.
    for x in (-80, 100):
        add('59900', 'green', x, -24, 0)
    for x in (-60, 80):
        add('3623', 'green', x, -8, -60)
    for z in (-40, -60):
        add('3069b', 'tan', 10, -8, z)
    add('64644', 'black', 100, -48, -60)
    # The perimeter course closes the roof edge and binds its supports.
    add('3795', 'white', 10, -32, 50)
    for x in (-60, 80):
        add('3710', 'blue', x, -32, 30, turn)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
