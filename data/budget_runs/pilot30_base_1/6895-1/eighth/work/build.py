"""An eighteen-piece reduction of the original Space Police rover."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Spy-Trak compact')
    quarter = spin(UP, 90)
    # Long chassis, with wide transverse platforms for the giant wheels.
    model.add('4732', color='black')
    model.add('3034', color='black', pose=move(0, -8, -60))
    model.add('3032', color='blue', pose=move(0, -8, 80))

    for side in (-1, 1):
        mount = model.add('2458', color='black',
                          pose=move(side * 70, 0, -60) @ spin(UP, side * 90))
        model.attach('2515a', color='black', to=mount.pin[0],
                     by=('socket', 0), orient=spin(UP, side * 90))

    # A shared rear axle leaves more pieces for the blue upper body.
    model.add('3700', color='black', pose=move(30, 0, 100) @ quarter)
    axle = model.add('3707', color='black', pose=move(0, 10, 100))
    for side in (-1, 1):
        model.attach('2515a', color='black', to=axle.axle[0],
                     by=('socket', 0), orient=spin(UP, side * 90), slide=-side * 83)

    # Preserve the long transparent canopy and blue cabin bulkhead.
    cabin = model.add('4033', color='blue', pose=move(0, -80, -50))
    hinge = model.attach('4315', color='black', to=cabin.open[0],
                         by=('hole', 0), orient=ID)
    model.attach('2507', color='trans red', to=hinge.hinge[0],
                 by=('hinge', 0), orient=ID)

    # Narrow lower supports clear the rear wheels; the police slope caps the body.
    model.add('3004', color='blue', pose=move(0, -32, 70))
    model.add('3004', color='blue', pose=move(0, -56, 70))
    model.add('3001', color='blue', pose=move(0, -80, 80) @ quarter)
    model.add('3298p53', color='black', pose=move(0, -104, 70))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
