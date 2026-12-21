"""An 18-piece Spy-Trak preserving the canopy, wheels and police colors."""

from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Spy-Trak compact')

    # Three overlapping plates form the chassis, including the recessed cockpit.
    spine = model.add('4732', color='black')
    front = model.attach(
        '3034', to=spine.hole[0], by=('stud', 7),
        orient=ID, color='black',
    )
    rear = model.attach(
        '3795', to=spine.hole[2], by=('stud', 3),
        orient=spin(UP, 90), color='black',
    )

    # The front wheels use integral pins; the rear pair share an eight-stud axle.
    for side in (-1, 1):
        orientation = spin(UP, 90 * side)
        mount = model.attach(
            '2458', to=front.hole.near((70 * side, 16, -80)),
            by=('stud', 0 if side == 1 else 1),
            orient=orientation, color='black',
        )
        model.attach(
            '2515a', to=mount.pin[0], by=('socket', 0),
            orient=orientation, color='black',
        )
    carrier = model.attach(
        '3700', to=rear.hole.near((10, 16, 90)), by=('open', 0),
        orient=spin(UP, 90), color='black',
    )
    axle = model.attach(
        '3707', to=carrier.socket[0], by=('axle', 0),
        orient=ID, slide=-10, color='black',
    )
    for side in (-1, 1):
        model.attach(
            '2515a', to=axle.axle[0], by=('socket', 0),
            orient=spin(UP, 90 * side), slide=-side * 83, color='black',
        )

    # Retain the full-length red canopy and its blue rear bulkhead.
    block = model.attach(
        '3001', to=spine.stud[0], by=('hole', 2), orient=ID, color='blue',
    )
    slope = model.attach(
        '3037', to=block.stud[0], by=('hole', 6),
        orient=spin(UP, 180), color='blue',
    )
    hinge = model.attach(
        '4315', to=slope.stud[0], by=('hole', 3), orient=ID, color='black',
    )
    model.attach(
        '2507', to=hinge.hinge[0], by=('hinge', 0),
        orient=ID, color='trans red',
    )

    # A narrow rear compartment carries the red glazing and original police print.
    window = model.attach(
        '4033', to=rear.stud.near((-10, 8, 90)), by=('hole', 0),
        orient=spin(UP, 90), color='blue',
    )
    model.attach(
        '3855b', to=window.hinge[0], by=('hinge', 0),
        orient=spin(UP, 90), color='trans red',
    )
    model.attach(
        '2362ap53', to=rear.stud.near((10, 8, 130)), by=('hole', 0),
        orient=spin(UP, -90), color='black',
    )
    return model


if __name__ == '__main__':
    from brickagent import check

    check(build())
