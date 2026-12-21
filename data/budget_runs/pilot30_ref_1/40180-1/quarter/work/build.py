"""A compact, 34-piece Bricktober theater."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Bricktober theater — compact')
    def put(part, color, x, y, z, turn=0, *, street=False):
        if not street:
            z += 10
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # The original six-by-eight pavement, with a smaller three-story theater.
    put('3036', 'black', 0, 0, -10, 90, street=True)
    for x in (-30, 30):
        put('3622', 'dark bluish grey', x, -24, 10, 90)
    put('3065', 'trans clear', 0, -24, -10)
    put('32000', 'dark bluish grey', 0, -24, 30)

    # Two floor plates tie the walls together and project over the entrance.
    for z in (-20, 20):
        put('3020', 'light bluish grey', 0, -32, z)
    put('3710', 'white', 0, -40, -30)

    # Masonry sides and back; the recessed front sits beneath the marquee.
    for x in (-30, 30):
        put('98283', 'dark tan', x, -56, 0, 90)
    for x in (-20, 20):
        put('98283', 'dark tan', x, -56, 30)
    # Upper story: tan front and back, clear windows in the sides.
    for z in (-10, 30):
        for x in (-20, 20):
            put('98283', 'dark tan', x, -80, z)
    for x in (-30, 30):
        put('3005', 'trans clear', x, -80, 10)
    for z in (0, 40):
        put('87079', 'dark blue', 0, -88, z)

    # Projecting illuminated sign with the original rounded white crown.
    holder = put('87087', 'white', -10, -64, -30)
    for y in (-88, -112):
        put('3004', 'medium blue', 0, y, -30)
    put('6091', 'white', -10, -144, -10)
    sign = model.attach('3710', color='white', to=holder.open[0],
                        by=('hole', 3), orient=spin((0, 0, 1), 90) @ spin((1, 0, 0), 90))
    for stud in sign.stud:
        model.attach('6141', color='trans yellow', to=stud, by=('tube', 0))

    # Red carpet, green pavement corners, and the original street bollard.
    for x in (-10, 10):
        put('3069b', 'red', x, -8, -30, 90, street=True)
    for x in (-40, 40):
        put('3023b', 'green', x, -8, -80, street=True)
    put('64644', 'black', -50, -48, -80, street=True)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
