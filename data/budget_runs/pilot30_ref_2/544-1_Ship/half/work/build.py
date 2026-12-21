"""A compact cargo ship, retaining the mast, winch and raised bridge."""
from brickagent import Assembly, move, spin, UP


def build():
    ship = Assembly('Ship')
    def put(part, color, x, y, z=0, turn=0):
        return ship.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Yellow hull. Staggered joints are tied together by the red gunwales.
    for z in (-20, 20):
        for x in (-120, -40, 40, 120):
            put('3001', 'yellow', x, 0, z)
        for x in (-190, 190):
            put('3002', 'yellow', x, 0, z)
        for x in (100, 180):
            put('3001', 'red', x, -24, z)
    for z in (-30, 30):
        put('3008', 'red', -140, -24, z)
        put('3009', 'red', 0, -24, z)

    # Blue bow platform and paired black winch drums.
    put('3001', 'blue', -200, -48, turn=90)
    put('3001', 'blue', -240, -72)
    for x in (-260, -220):
        put('3137c05', 'black', x, -96, turn=90)

    # Mast with a red-tipped crossbar.
    for y in (-120, -144, -168, -192):
        put('3004', 'yellow', -210, y, turn=90)
    put('3010', 'yellow', -210, -216, turn=90)
    put('3004', 'yellow', -210, -240, turn=90)
    for z in (-30, 30):
        put('3005', 'red', -210, -240, z)
    put('3004', 'yellow', -210, -264, turn=90)
    put('3001', 'blue', -40, -24)
    put('3299', 'red', -40, -48)

    # Three tall window frames and a solid aft cabin wall.
    for y in (-48, -72):
        put('3001', 'white', 200, y, turn=90)
    for z in (-20, 20):
        put('3003', 'white', 200, -96, z)
    put('3853', 'white', 90, -96, turn=-90)
    put('3853', 'white', 140, -96, -30)
    put('3853', 'white', 140, -96, 30, 180)
    for z in (-34, 34):
        put('3854', 'white', 106, -92, z, 90)

    # Red wheelhouse, wraparound glazing and overhanging roof.
    put('3004', 'red', 90, -120, turn=90)
    put('3010', 'red', 170, -120, turn=90)
    for z in (-30, 30):
        put('3010', 'red', 120, -120, z)
        put('3004', 'trans clear', 120, -144, z)
    for z in (-20, 20):
        put('3004', 'trans clear', 90, -144, z, 90)
    put('3004', 'trans clear', 170, -144, turn=90)
    for z in (-20, 20):
        put('3034', 'red', 140, -152, z)
    return ship


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
