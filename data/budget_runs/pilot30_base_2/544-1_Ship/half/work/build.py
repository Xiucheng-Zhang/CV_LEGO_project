"""A compact 55-piece version of the classic cargo ship."""
from brickagent import Assembly, move, spin, UP


def build():
    ship = Assembly('compact_ship')

    def put(part, color, x, y, z=0, turn=0):
        return ship.add(part, color=color,
                        pose=move(x, y, z) @ spin(UP, turn))

    # The yellow keel is also the floor. Long red gunwales tie its
    # staggered joints together; deck fittings bridge the two rows.
    for z in (-20, 20):
        for x in (-180, -100, -20, 60):
            put('3001', 'yellow', x, 0, z)
        for x in (130, 190):
            put('3002', 'yellow', x, 0, z)
    for z in (-30, 30):
        put('3008', 'red', -140, -24, z)
        put('3009', 'red', 0, -24, z)
        put('3010', 'red', 100, -24, z)
    for z in (-20, 20):
        put('3001', 'red', 180, -24, z)
    put('3001', 'blue', -40, -24)
    put('3299', 'red', -40, -48)

    # The projecting blue bow and yellow bearing support both wheels.
    put('3001', 'blue', -200, -24)
    put('3002', 'blue', -230, -48)
    put('3003', 'yellow', -160, -48)
    for x in (-200, -160):
        put('3137c05', 'black', x, -72, turn=90)
    for n in range(4):
        put('3004', 'yellow', -150, -96 - 24*n, turn=90)
    put('3010', 'yellow', -150, -192, turn=90)
    for y in (-216, -240):
        put('3004', 'yellow', -150, y, turn=90)
    for z in (-30, 30):
        put('3005', 'red', -150, -216, z)

    # Tall white window frames give the cabin its original three-brick
    # height with very few pieces. The two rear panes close its stern.
    put('3853', 'white', 140, -96, -30)
    put('3853', 'white', 140, -96, 30, turn=180)
    put('3853', 'white', 190, -96, turn=90)
    put('3854', 'white', 194, -92, -34, turn=180)
    put('3854', 'white', 194, -92, 34, turn=0)
    for z in (-20, 20):
        put('3034', 'red', 140, -104, z)
    for z in (-30, 30):
        put('3004', 'trans clear', 120, -128, z)
        put('3004', 'red', 160, -128, z)
    put('3004', 'trans clear', 90, -128, turn=90)
    for z in (-20, 20):
        put('3020', 'red', 160, -136, z)
        put('3021', 'red', 90, -136, z)
    put('3005', 'blue', 70, -160, -30)
    put('3005', 'blue', 190, -160, 30)
    put('3003', 'red', 120, -160)
    return ship


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
