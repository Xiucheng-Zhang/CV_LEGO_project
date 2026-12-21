"""A compact, 55-piece interpretation of the blue town house."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Blue town house')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    ground = put('3857', 'green', 0, 0, 0)

    # Tall glazing and solid blue side walls, seated directly on the lawn.
    for x in (-40, 40):
        put('4347c01', 'yellow', x, -120, -30)
    for x in (-90, 90):
        for level in range(1, 6):
            put('3622', 'blue', x, -24 * level, -10, 90)
    put('3028', 'blue', 0, -128, 40)

    # Overhanging eaves, three upstairs windows and blue cheeks.
    for x in (-40, 40):
        put('3297', 'red', x, -152, -10)
    for x in (-40, 0, 40):
        put('3081bc01', 'yellow', x, -176, 30)
    for x in (-70, 70):
        put('3010', 'blue', x, -152, 60, 90)
        put('3010', 'blue', x, -176, 60, 90)

    # Three overlapping courses give the characteristic tall red roof.
    for row in range(3):
        for x in (-80, 0, 80):
            put('3297', 'red', x, -200 - 24 * row, 30 + 40 * row)
    for x in (-80, 0):
        put('3299', 'red', x, -272, 120)
    put('3300', 'red', 60, -272, 120)
    for y in (-272, -296):
        put('3003', 'red', 100, y, 120)
    put('3062b', 'black', 110, -320, 130)

    # The lower entrance wing retains its yellow door and flat red roof.
    for level in range(1, 6):
        put('3009', 'blue', -260, -24 * level, 50)
    put('3861c', 'yellow', -130, -120, 50, 90)
    put('3033', 'red', -220, -128, 60)

    # Garden wall and the striped parasol beside a white table and chair.
    for level in (1, 2):
        wall = put('3008', 'blue', 240, -24 * level, 130)
    pole = model.attach('3957a', to=wall.stud[-1], by=('tube', 0),
                        orient=ID, color='light grey')
    model.attach('3960p04', to=pole.bar[0], by=('cross', 0),
                 orient=ID, slide=40, color='white')
    put('3003', 'white', 200, -24, 0)
    put('3031', 'white', 200, -32, 0)
    put('4079', 'white', 280, -8, 0, 90)

    put('3022', 'black', -260, -8, -120)
    box = put('4345ap03', 'yellow', -260, -56, -120)
    model.attach('4346p03', to=box.hinge[0], by=('hinge', 0),
                 orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
