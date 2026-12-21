from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('Bricktober store — compact')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Two broad foundation plates, tied together by the front wall supports.
    put('3030', 'black', 10, 0, 50)
    put('3030', 'black', 10, 0, -30)
    # Continuous white side and rear walls.
    for x in (-80, 100):
        put('3010', 'white', x, -24, 50, 90)
    for x in (-30, 50):
        put('3010', 'white', x, -24, 80)
    for x in (-60, 80):
        put('3004', 'blue', x, -24, 10, 90)
    # Yellow entrance frame projects in front of the blue facade.
    for x in (-20, 40):
        put('3005', 'yellow', x, -24, -20)
    put('2431', 'yellow', 10, -32, -20)
    for x in (-30, 50):
        put('3710', 'blue', x, -32, 0)
    # White ledge closes the perimeter and supports the inset upper story.
    for x in (-70, 90):
        put('3020', 'white', x, -32, 50, 90)
    put('3795', 'white', 10, -32, 70)
    for x in (-30, 10, 50):
        put('32028', 'red', x, -40, 0)
    for x in (-60, 80):
        put('3023b', 'blue', x, -40, 10, 90)
    put('3666', 'blue', 10, -40, 60)
    # Broad blue crown with a smooth tiled roof.
    for x in (-50, 70):
        put('3001', 'blue', x, -64, 30, 90)
    for z in (0, 60):
        put('30414', 'blue', 10, -64, z, 180 if z == 0 else 0)
    for x in (-30, 50):
        for z in (10, 50):
            put('87079', 'blue', x, -72, z)
    # A light path leads to the entrance; the two conical trees frame it.
    for z in (-40, -60):
        put('3069b', 'tan', 10, -8, z)
    for x in (-80, 100):
        put('59900', 'green', x, -24, 0)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
