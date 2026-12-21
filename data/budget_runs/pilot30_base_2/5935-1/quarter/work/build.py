"""A 48-piece Island Hopper, retaining the hull, twin props and broad wings."""
from brickagent import Assembly, UP, move, spin


def build():
    """Return one connected model using only the original part inventory."""
    model = Assembly('Island Hopper — reduced')

    def add(part, color, x=0, y=0, z=0, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Boat-shaped black keel and white waterline.
    add('3032', 'black')
    add('50303', 'black', z=-110)
    add('50303', 'black', z=110, turn=180)
    add('2626', 'white', y=-24, z=-140)
    add('2626', 'white', y=-24, z=140, turn=180)
    for side in (-1, 1):
        add('3008', 'white', x=side*50, y=-24, turn=90)

    # Tapered red bow and original transparent cockpit.
    for side, wedge in ((-1, '6564'), (1, '6565')):
        add(wedge, 'red', side*20, -48, -170)
        add(wedge, 'red', side*40, -48, -110)
    add('3002', 'red', y=-48, z=-110, turn=90)
    add('2437', 'trans brown', y=-80, z=-90)
    for side in (-1, 1):
        for z in (-20, 60):
            add('2377', 'red', side*50, -72, z, 90*side)
        add('3032', 'light grey', side*60, -80, 0, 90)
    add('4213', 'light grey', y=-96, z=-60, turn=180)
    add('3031', 'light grey', y=-88, z=0)
    add('32083', 'light grey', y=-104, z=80, turn=90)

    # Large one-piece wing panels replace the original hinge structure.
    add('30355', 'light grey', -200, -88, 0, -90)
    add('30356', 'light grey', 200, -88, 0, 90)

    # The rear hull carries a long, low tail boom.
    add('3004', 'red', -10, -48, 160, 90)
    add('3004', 'red', 10, -48, 160, 90)
    add('4856', 'red', y=-72, z=170)
    add('4856', 'red', y=-96, z=250)
    add('3037', 'light grey', -10, -104, 220, 90)
    add('2413', 'light grey', -90, -104, 300, -90)
    add('2413', 'light grey', 90, -104, 300, 90)
    add('6239', 'black', y=-112, z=310)

    for side in (-1, 1):
        # Compact engine block with a pin-mounted three-blade propeller.
        engine = add('2458', 'dark grey', side*120, -112, -50)
        model.attach('30332', to=engine.pin[0], by=('socket', 0),
                     orient=spin((0, 0, 1), 120), color='brown')
        add('3010', 'red', side*110, -112, 0, 90)
        add('3795', 'red', side*120, -120, 0, 90)
        # Underwing float: strut, red deck, white hull and green sole.
        add('4864ap01', 'black', side*110, -80, 0, 90)
        add('3795', 'red', side*120, -32, 0, 90)
        add('3003', 'white', side*120, -24, 0)
        add('3020', 'green', side*120, 0, 0, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
