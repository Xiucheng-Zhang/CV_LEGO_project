"""Reduced red truck and low-loader, made only from the source inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Truck and low-loader')

    def put(stem, color, x, y, z, angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Long plates replace the original layered chassis.
    put('3029', 'black', 0, -8, 40, 90)
    put('3020', 'red', 0, 0, -40)
    put('2445', 'black', 0, -16, 240, 90)
    put('3032', 'dark bluish grey', 0, -8, 380, 90)
    put('3032', 'dark bluish grey', 0, -8, 500, 90)
    put('3035', 'black', 0, 0, 460, 90)

    # Two tractor axles and the characteristic three-axle trailer.
    for z, y, tyre in [(-40, 8, '30648'), (120, 0, '30391'),
                       (380, 8, '30648'), (460, 8, '30648'),
                       (540, 8, '30648')]:
        axle = put('6249', 'dark bluish grey', 0, y, z)
        for side in (0, 1):
            rim = model.attach('51377', to=axle.pin[side], by=('socket', 0),
                               orient=spin(UP, -90 if side == 0 else 90),
                               color='metallic silver')
            model.attach(tyre, to=rim.fixed[0], by=('fixed', 0),
                         color='rubber black')

    # Six-stud-wide cab, with its original glazing and sloping roof.
    put('3003', 'red', 0, -32, -20)
    put('3032', 'red', 0, -40, -20)
    for x in (-50, 50):
        put('3010', 'red', x, -64, -20, 90)
    for x in (-30, 30):
        grille_mount = put('4070', 'red', x, -64, -50)
        model.attach('2412b', to=grille_mount.open[0],
                     by=('hole', 0 if x < 0 else 1),
                     orient=spin((1, 0, 0), 90), color='metallic silver')
    put('4176', 'trans brown', 0, -112, -30)
    put('4864a', 'trans brown', -50, -112, 0, 90)
    put('4864a', 'trans brown', 50, -112, 0, -90)
    put('3032', 'red', 0, -120, -20)
    put('43710', 'red', 30, -144, 10)
    put('43711', 'red', -30, -144, 10)
    put('3003', 'red', 0, -144, 0)
    put('3039', 'red', 0, -144, -30)
    # A single upright plate closes the cab back.
    back = put('2436a', 'red', 0, -48, 10, 180)
    model.attach('3032', to=back.open[0], by=('hole', 19),
                 orient=spin((1, 0, 0), -90), color='red')
    # Low red side rails at the head of the trailer.
    for x in (-30, 30):
        put('3010', 'red', x, -32, 340, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
