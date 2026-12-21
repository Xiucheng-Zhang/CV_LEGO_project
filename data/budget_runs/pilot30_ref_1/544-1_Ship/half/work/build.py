from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('Compact cargo ship')

    def add(part, color, x, y, z=0, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # A broad yellow waterline, tied together by the deck above it.
    for z in (-20, 20):
        for x in (-120, -40, 40, 120):
            add('3001', 'yellow', x, -24, z)
        add('3003', 'yellow', -180, -24, z)
    # The stern extends two studs beyond the waterline.
    for z in (-30, 30):
        add('3008', 'red', -120, -48, z)
        add('3010', 'red', 0, -48, z)
    for z in (-20, 20):
        add('3001', 'red', 120, -48, z)
    add('3001', 'red', 60, -48, turn=90)
    add('3001', 'red', 180, -48, turn=90)

    # Raised blue bow and the two black winches.
    add('3001', 'blue', -160, -48)
    add('3001', 'blue', -160, -72, turn=90)
    add('3002', 'blue', -210, -72)
    add('3002', 'yellow', -170, -96)
    for x in (-180, -140):
        add('3137c05', 'black', x, -120, turn=90)

    # Tall mast with its red-tipped crossbar.
    for y in (-144, -168, -192):
        add('3004', 'yellow', -130, y, turn=90)
    add('3010', 'yellow', -130, -216, turn=90)
    for z in (-10, 10):
        add('3005', 'yellow', -130, -240, z)
    for z in (-30, 30):
        add('3005', 'red', -130, -240, z)
    for y in (-264, -288):
        add('3004', 'yellow', -130, y, turn=90)

    # Three full-height white window frames form the lower cabin.
    add('3853', 'white', 50, -120, turn=-90)
    add('3853', 'white', 100, -120, -30)
    add('3853', 'white', 100, -120, 30, turn=180)
    for y in (-72, -96):
        add('3001', 'white', 160, y, turn=90)
    for z in (-20, 20):
        add('3003', 'white', 160, -120, z)
    for z in (-20, 20):
        add('3034', 'red', 100, -128, z)

    # Compact glazed bridge and flat red roof.
    for color, y in [('red', -152), ('trans clear', -176)]:
        for x in (70, 130):
            add('3004', color, x, y, turn=90)
        for z in (-30, 30):
            add('3010' if color == 'red' else '3004', color, 100, y, z)
    for z in (-20, 20):
        add('3020', 'red', 100, -184, z)
    add('3003', 'red', 100, -208)
    add('3005', 'blue', 130, -208, 30)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
