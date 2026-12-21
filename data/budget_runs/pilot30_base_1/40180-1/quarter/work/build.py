"""A compact, 34-piece Bricktober theater."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Bricktober theater — compact')
    turn = spin(UP, 90)

    def put(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    put('3036', 'black', 0, 0, 10, turn)
    # Hollow ground floor: gray walls surround the glass entrance.
    for x in (-30, 30):
        put('3622', 'dark bluish grey', x, -24, 60)
    for x in (-50, 50):
        put('32000', 'dark bluish grey', x, -24, 30, turn)
    put('3065', 'trans clear', 0, -24, 0)

    # The middle floor projects over the entrance to carry the marquee.
    for x in (-40, 40):
        put('3020', 'light bluish grey', x, -32, 30, turn)
    put('3020', 'light bluish grey', 0, -32, 10, turn)

    for x in (-40, 0, 40):
        put('98283', 'dark tan', x, -56, 0)
        put('98283', 'dark tan', x, -56, 40 if x == 0 else 60)
    for x in (-50, 50):
        put('98283', 'dark tan', x, -56, 30, turn)

    # Upper-story windows, masonry parapet, and the broad navy roof.
    for x in (-40, 0, 40):
        put('98283', 'dark tan', x, -80, 40 if x == 0 else 60)
    for x in (-50, 50):
        put('3065', 'trans clear', x, -80, 30, turn)
    for x in (-40, 40):
        put('87079', 'dark blue', x, -88, 30, turn)
    put('3068b', 'dark blue', 0, -88, 50)

    # White blade sign with four yellow lamps and its curved crown.
    put('87087', 'white', -10, -80, 0, spin(UP, 180))
    support = put('87087', 'white', -10, -104, 0)
    vertical = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    sign = model.attach('3710', to=support.open[0], by=('hole', 1),
                        orient=vertical, color='white')
    for stud in sign.stud:
        model.attach('6141', to=stud, by=('tube', 0), color='trans yellow')
    model.attach('6091', to=support.stud[0], by=('hole', 1),
                 orient=ID, color='white')

    put('3710', 'white', 0, -40, -20)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
