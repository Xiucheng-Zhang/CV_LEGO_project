"""A 34-piece reduction of the Bricktober toy shop."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('Small toy shop')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The original two plates retain the footprint; wall footings bridge them.
    put('3030', 'black', 10, 0, 50)
    put('3030', 'black', 10, 0, -30)
    for x in (-70, 90):
        put('3020', 'white', x, -8, 30, 90)
    put('3795', 'white', 10, -8, 50)
    for x in (-80, 100):
        put('3710', 'blue', x, -16, 30, 90)
        put('3010', 'white', x, -40, 30, 90)
    put('3666', 'blue', 10, -16, 60)
    for x in (-30, 50):
        put('3010', 'white', x, -40, 60)

    # Blue entrance piers, the yellow door surround, and the red fascia.
    for x in (-50, 70):
        put('3004', 'blue', x, -32, 0)
    for x in (-20, 40):
        put('3005', 'yellow', x, -24, -20)
    put('2431', 'yellow', 10, -32, -20)
    for x in (-30, 10, 50):
        put('32028', 'red', x, -40, 0)
    for x in (-60, 80):
        put('3023b', 'blue', x, -40, 10, 90)

    # Broad flat blue roof, using the original roof's four-brick frame.
    for z in (0, 60):
        put('30414', 'blue', 10, -64, z)
    for x in (-50, 70):
        put('3001', 'blue', x, -64, 30, 90)
    for x in (-30, 50):
        for z in (10, 50):
            put('87079', 'blue', x, -72, z)

    # Flush blue sign above the red fascia, and a pale entrance path.
    model.add('2431', color='blue',
              pose=move(10, -54, -18) @ spin((1, 0, 0), 90))
    put('3069b', 'tan', 10, -8, -40)

    for x in (-80, 100):
        put('59900', 'green', x, -24, -20)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
