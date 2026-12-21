"""A compact 55-piece interpretation of the classic cargo ship."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('compact_ship')

    def put(part, color, x, y, z=0, angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, -angle))

    # Broad yellow hull, stitched together by the long red gunwales.
    for z in (-20, 20):
        for x in (-140, -60, 20, 100):
            put('3001', 'yellow', x, 0, z)
        put('3003', 'yellow', 160, 0, z)
    for z in (-30, 30):
        put('3008', 'red', -100, -24, z)
        put('3009', 'red', 40, -24, z)
        put('3010', 'red', 140, -24, z)
    put('3002', 'red', 150, -24)

    # Blue projecting bow and the paired black winch blocks.
    put('3001', 'blue', -160, -48, angle=90)
    put('3002', 'blue', -190, -72)
    put('3002', 'yellow', -130, -72)
    put('3137c05', 'black', -140, -96, angle=90)
    put('3137c05', 'black', -100, -96, angle=90)

    # Slim mast and its red-tipped crossbar.
    for y in (-120, -144, -168, -192):
        put('3004', 'yellow', -90, y, angle=90)
    put('3010', 'yellow', -90, -216, angle=90)
    put('3004', 'yellow', -90, -240, angle=90)
    put('3004', 'yellow', -90, -264, angle=90)
    for z in (-30, 30):
        put('3005', 'red', -90, -240, z)

    # Recessed red cargo hatches.
    put('3300', 'red', -100, -24)
    put('3299', 'red', -40, -24)
    put('3300', 'red', 20, -24)

    # White deckhouse, retaining the original opening window frames.
    for y in (-48, -72):
        put('3001', 'white', 160, y, angle=90)
    for z in (-20, 20):
        put('3003', 'white', 160, -96, z)
    put('3853', 'white', 50, -96, angle=90)
    put('3853', 'white', 100, -96, -30)
    put('3853', 'white', 100, -96, 30, 180)
    put('3854', 'white', 46, -92, 34)
    put('3854', 'white', 46, -92, -34, 180)
    put('3854', 'white', 134, -92, 34, 90)
    put('3854', 'white', 134, -92, -34, 90)

    # Red bridge sill, clear windows, roof, and navigation details.
    for z in (-20, 20):
        put('3001', 'red', 100, -120, z)
    put('3004', 'trans clear', 70, -144, angle=90)
    for z in (-30, 30):
        put('3004', 'trans clear', 100, -144, z)
    put('3001', 'red', 140, -144, angle=90)
    for z in (-20, 20):
        put('3034', 'red', 100, -152, z)
    put('3005', 'blue', 70, -176, 30)
    put('3003', 'red', 100, -176)
    return model


if __name__ == '__main__':
    from brickagent import check
    ship = build()
    check(ship)
    ship.write('model.mpd')
