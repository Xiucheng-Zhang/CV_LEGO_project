"""A 32-piece Super Soarer, preserving the wings, canopy and swept tail."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Super Soarer - 32 pieces')

    def put(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    along = spin(UP, 90)
    reverse = spin(UP, 180)

    # Overlapping plates form a continuous fuselage and wing spar.
    put('3034', 'black', 0, 0, 70, along)
    put('3034', 'light bluish grey', 0, -8, 130, along)
    put('41767', 'yellow', -20, -24, -30)
    put('41768', 'yellow', 20, -24, -30)
    put('3003', 'yellow', 0, -24, 30)
    put('3020', 'black', 0, -32, 10, along)
    put('30602', 'trans brown', 0, -32, -10)
    put('30602', 'trans brown', 0, -32, 30, reverse)

    bracket = put('44728', 'white', 0, -32, -60)
    model.attach('3942b', color='black', to=bracket.open[0],
                 by=('hole', 1), orient=spin((1, 0, 0), 90))

    # Broad yellow wings with the original blue trailing stripe and white tips.
    put('50304', 'yellow', 120, -16, 100, spin(UP, 90))
    put('50305', 'yellow', -120, -16, 100, spin(UP, -90))
    for side in (-1, 1):
        put('3832', 'yellow', side * 100, -16, 150)
        put('4162', 'dark blue', side * 100, -24, 140)
        put('43722' if side < 0 else '43723', 'white', side * 200, -24, 140)

    put('3832', 'yellow', 0, -24, 170, along)
    for side in (-1, 1):
        put('4162', 'white', side * 10, -32, 150, along)

    # Tailplane and the narrow, red-tipped vertical stabilizer.
    put('2419', 'yellow', 0, -16, 260)
    for side in (-1, 1):
        put('2431', 'dark blue', side * 60, -24, 280)
    for z in (240, 260):
        put('3794b', 'white', 0, -32, z)
    put('3040b', 'yellow', 0, -56, 240)
    put('3665b', 'yellow', 0, -56, 260, reverse)
    put('3040b', 'yellow', 0, -80, 260)
    put('3005', 'yellow', 0, -80, 280)
    put('54200', 'trans red', 0, -80, 260)
    put('54200', 'trans red', 0, -80, 280, reverse)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
