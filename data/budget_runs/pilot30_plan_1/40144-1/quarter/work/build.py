from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('reduced_toy_store')
    def put(part, color, x, y, z, rotation=0, shifted=True):
        return model.add(part, color=color,
                         pose=move(x, y, z + (20 if shifted else 0)) @ spin(UP, rotation))

    # The two foundation halves are tied together by the side walls.
    put('3030', 'black', 0, 0, -40, shifted=False)
    put('3030', 'black', 0, 0, 40, shifted=False)
    for x in (-90, 90):
        put('3710', 'blue', x, -8, 0, 90)
        put('3710', 'blue', x, -16, 0, 90)
        put('3010', 'white', x, -40, 0, 90)
    for x in (-40, 40):
        put('3010', 'white', x, -24, 30)
    put('3795', 'white', 0, -32, 20)
    put('3666', 'blue', 0, -40, 30)

    # Recessed entrance and the projecting yellow surround.
    for x in (-60, 60):
        put('3004', 'blue', x, -24, -30)
    for x in (-30, 30):
        put('3005', 'yellow', x, -24, -50)
    put('2431', 'yellow', 0, -32, -50)
    put('3023b', 'trans clear', 0, -8, -30)

    # A blue lintel joins the entrance to the two front supports.
    put('3666', 'blue', 0, -32, -30)
    # The projecting rail is a thin red strip above the yellow doorway.
    for x in (-40, 0, 40):
        put('32028', 'red', x, -40, -30)
    for z in (-30, 30):
        put('30414', 'blue', 0, -64, z, 180 if z < 0 else 0)
    for x in (-60, 60):
        put('3001', 'blue', x, -64, 0, 90)
    for x in (-40, 40):
        put('87079', 'blue', x, -72, -20)
        put('87079', 'blue', x, -72, 20)

    for x in (-90, 90):
        put('59900', 'green', x, -24, -50)
    put('3069b', 'tan', 0, -8, -70, shifted=False)
    put('3069b', 'tan', 0, -8, -50, shifted=False)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
