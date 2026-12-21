from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Reduced truck and trailer')
    turn = spin(UP, 90)

    def put(part, color, x, y, z, orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    # Overlapping plates form one continuous chassis and trailer drawbar.
    put('3029', 'black', 0, -32, 80, turn)
    put('2445', 'black', 0, -40, 280, turn)
    put('3035', 'black', 0, -32, 460, turn)
    put('3032', 'dark bluish grey', 0, -24, 440, turn)
    put('3032', 'dark bluish grey', 0, -24, 560, turn)
    put('3020', 'red', 0, -24, -20)

    # Six complete axles retain the characteristic twelve-wheel stance.
    for z, y, tyre in [(-20, -16, '30648'), (80, -24, '30391'),
                       (160, -24, '30391'), (400, -16, '30648'),
                       (500, -16, '30648'), (600, -16, '30648')]:
        axle = put('6249', 'dark bluish grey', 0, y, z)
        for i, angle in [(0, -90), (1, 90)]:
            rim = model.attach('51377', color='metallic silver',
                               to=axle.pin[i], by=('socket', 0),
                               orient=spin(UP, angle))
            model.attach(tyre, color='rubber black',
                         to=rim.fixed[0], by=('fixed', 0),
                         orient=spin(UP, angle))

    # Curved shoulders carry a broad glazed cab. Vertical panels provide
    # its front bumper and solid back without stacks of small bricks.
    put('6215', 'red', 40, -56, 20)
    put('6215', 'red', -40, -56, 20, spin(UP, 180))
    put('3010', 'red', 0, -80, 10)
    put('3032', 'red', 0, -88, 0)
    front = put('2436a', 'red', 0, -96, -30)
    model.attach('45677', color='red', to=front.open[3],
                 by=('hole', 9), orient=spin((1, 0, 0), 90))
    put('4176', 'trans brown', 0, -144, -10)
    put('3032', 'red', 0, -152, 0)
    put('45677', 'red', 0, -168, 30)
    put('2436a', 'red', 0, -144, 30, spin(UP, 180))
    put('3032', 'red', 0, -124, 52,
        Pose(rot=(-1, 0, 0, 0, 0, -1, 0, -1, 0)))

    # Raised side rails on the front of the low trailer deck.
    for x in (-30, 30):
        put('4864a', 'trans brown', x, -80, 400, turn)
        put('3010', 'red', x, -104, 400, turn)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
