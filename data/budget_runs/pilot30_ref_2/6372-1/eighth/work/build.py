from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced Town House')
    def add(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    base = add('3857', 'green', 0, 0, 0)
    # Tall glazed panels carry the main floor and roof.
    for x in (-40, 40):
        add('4347c01', 'yellow', x, -120, 30)
    add('3028', 'blue', 0, -128, 80)
    for x in (-40, 40):
        add('3297', 'red', x, -152, 30)
    for x in (-20, 20):
        add('3081bc01', 'yellow', x, -200, 30)
    for y, z in ((-176, 50), (-200, 70)):
        for x in (-60, 60):
            add('3039', 'red', x, y, z)
    for y, z in ((-224, 70), (-248, 110)):
        for x in (-40, 40):
            add('3297', 'red', x, y, z)
    add('3003', 'red', 60, -272, 120)
    add('3062b', 'black', 70, -296, 130)

    # Low side wing: a blue wall, yellow door and a broad red flat roof.
    for y in (-24, -48, -72, -96, -120):
        add('3009', 'blue', -290, y, 100, 90)
    add('3861c', 'yellow', -170, -120, 70, 90)
    add('3033', 'red', -220, -128, 100)

    # Patio parasol and the yellow garden mailbox.
    pole = model.attach('3957a', to=base.stud.near((270, 0, 110)),
                        by=('tube', 0), orient=ID, color='light grey')
    model.attach('3960p04', to=pole.bar[0], by=('cross', 0),
                 orient=ID, slide=40, color='white')
    add('4345ap03', 'yellow', -260, -48, -140)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
