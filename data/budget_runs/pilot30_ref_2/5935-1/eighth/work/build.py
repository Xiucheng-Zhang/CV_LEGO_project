"""A simplified twin-prop Island Hopper, built from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Island Hopper')

    def put(part, color, x, y, z, yaw=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, yaw))

    # The two boat mouldings and long white rails form the flying-boat hull.
    put('2626', 'white', 0, 0, -100)
    put('2626', 'white', 0, 0, 140, 180)
    for x in (-30, 30):
        put('3008', 'white', x, -24, 20, 90)
    put('3032', 'light grey', 0, -32, 20, 90)

    # Large original wing mouldings replace the many small wing-root pieces.
    put('30355', 'light grey', -140, -40, 0, -90)
    put('30356', 'light grey', 140, -40, 0, 90)
    put('32083', 'light grey', 0, -64, 0)

    # A pin brick carries each original three-bladed propeller.
    for x in (-140, 140):
        put('3795', 'red', x, -48, 0, 90)
        mount = put('2458', 'dark grey', x, -72, -50)
        model.attach('30332', color='brown', to=mount.pin[0],
                     by=('socket', 0), orient=spin((0, 0, 1), -90), slide=5)

    # Red bow and the original transparent cockpit.
    put('6564', 'red', -20, -24, -130)
    put('6565', 'red', 20, -24, -130)
    put('2437', 'trans brown', 0, -56, -90)

    # Red cabin sides and a broad gray deck close the aft fuselage.
    for x in (-30, 30):
        put('3010', 'red', x, -24, 140, 90)
    put('3032', 'light grey', 0, -32, 140, 90)

    # Tapered tail boom, horizontal stabilizers and the tall black fin.
    put('4856', 'red', 0, -24, 230)
    put('2413', 'light grey', -90, -32, 280, -90)
    put('2413', 'light grey', 90, -32, 280, 90)
    put('6239', 'black', 0, -40, 270)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
