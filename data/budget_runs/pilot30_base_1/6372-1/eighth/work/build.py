from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Town house')
    base = model.add('3857', color='green')

    def place(stem, color, x, y, z, rotation=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rotation)

    # The two original glazed panels make the full ground-floor facade.
    for x in (-40, 40):
        place('4347c01', 'yellow', x, -120, -10)
    # Interlocked side walls; longer upper courses carry the rear of the roof.
    for x in (-90, 90):
        for level in range(5):
            stem = '3009' if level < 3 else '3008'
            place(stem, 'blue', x, -24 * (level + 1), 40 if level < 3 else 60,
                  spin(UP, 90))
    place('3033', 'red', 0, -128, 20)
    for x in (-40, 40):
        place('3297', 'red', x, -152, -30)
    for x in (-20, 20):
        place('3081bc01', 'yellow', x, -176, -10, spin(UP, 180))
    # Three overlapping courses reproduce the original tall, single-pitch roof.
    for row in range(3):
        for x in (-40, 40):
            place('3297', 'red', x, -200 - 24 * row, 30 + 40 * row)
    chimney = place('3003', 'red', 60, -272, 100)
    model.attach('3062b', color='black', to=chimney.stud[3], by=('tube', 0), orient=ID)
    pole = model.attach('3957a', color='light grey', to=base.stud.near((230, 0, 90)),
                        by=('tube', 0), orient=ID)
    model.attach('3960p04', color='white', to=pole.bar[0], by=('cross', 0),
                 orient=ID, slide=40)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
