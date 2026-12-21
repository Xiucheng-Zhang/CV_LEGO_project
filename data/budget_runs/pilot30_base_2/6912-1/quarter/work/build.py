"""A 32-piece Super Soarer with broad striped wings and a swept tail."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Super Soarer — 32 pieces')

    def put(part, color, x, y, z, rotation=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rotation)

    quarter = spin(UP, 90)
    back = spin(UP, 180)
    # The raised fuselage overlaps the nose floor and both wing roots.
    put('3832', 'yellow', 0, -8, 120, quarter)
    put('3034', 'black', 0, 0, 0, quarter)

    for side in (-1, 1):
        put('3832', 'yellow', side * 100, 0, 100)
        put('50304' if side == 1 else '50305', 'yellow',
            side * 120, 0, 50, spin(UP, side * 90))
        put('4162', 'dark blue', side * 100, -8, 110)
        put('43723' if side == 1 else '43722', 'white', side * 200, -8, 90)
        put('41770' if side == 1 else '41769', 'dark blue', side * 40, -8, 60)
        put('4162', 'white', side * 10, -16, 100, quarter)

    # Tapered yellow nose, dark cockpit floor, and the two canopy halves.
    put('41767', 'yellow', -20, -24, -40)
    put('41768', 'yellow', 20, -24, -40)
    put('3020', 'black', 0, -32, -20, quarter)
    put('30602', 'trans brown', 0, -32, -40)
    put('30602', 'trans brown', 0, -32, 0, back)
    bracket = put('44728', 'white', 0, -32, -70)
    model.attach('3942b', to=bracket.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='black')

    # A compact horizontal tail and tall, swept, red-tipped vertical fin.
    put('2419', 'yellow', 0, -16, 210)
    for side in (-1, 1):
        put('2431', 'dark blue', side * 40, -24, 230)
    front_jumper = put('3794b', 'white', 0, -24, 190)
    model.attach('3040b', to=front_jumper.open[0], by=('hole', 1),
                 orient=ID, color='yellow')
    jumper = put('3794b', 'white', 0, -24, 210)
    fin = model.attach('3665b', to=jumper.open[0], by=('hole', 0),
                       orient=back, color='yellow')
    upper = model.attach('3040b', to=fin.stud[0], by=('hole', 1),
                         orient=ID, color='yellow')
    aft = model.attach('3005', to=fin.open[0], by=('hole', 0),
                       orient=ID, color='yellow')
    model.attach('54200', to=upper.stud[0], by=('hole', 0), orient=ID, color='trans red')
    model.attach('54200', to=aft.stud[0], by=('hole', 0), orient=back, color='trans red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
