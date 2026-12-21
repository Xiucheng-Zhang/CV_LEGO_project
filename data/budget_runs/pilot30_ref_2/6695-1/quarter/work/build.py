"""A compact Shell tanker using 26 pieces from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact Shell tanker')
    turn = spin(UP, 90)
    reverse_turn = spin(UP, -90)
    model.add('3832', color='black', pose=move(0, 0, 60) @ turn)

    # Original complete wheel hubs, with their matching treaded tyres.
    for z in (0, 140):
        model.add('122c01', color='black', pose=move(0, 8, z) @ spin(UP, 180))
        for x, rotation in ((-30, reverse_turn), (30, turn)):
            model.add('4084', color='black', pose=move(x, 14, z) @ rotation)

    model.add('3020', color='black', pose=move(0, -8, 0) @ turn)
    cab = model.add('4211', color='red', pose=move(0, -24, 0))
    left = model.attach('3821p60', to=cab.stud[0], by=('hole', 0), orient=ID, color='white')
    model.attach('3822p60', to=cab.stud[2], by=('hole', 0), orient=ID, color='white')
    glass = model.attach('3823', to=left.stud[0], by=('hole', 1), orient=ID, color='trans clear')
    model.attach('4213', to=glass.open[0], by=('hole', 0), orient=ID, color='white')
    model.attach('4175', to=glass.hole[2], by=('stud', 0), orient=ID, color='black')

    # Yellow lower tank, the thin red stripe, and the white chamfered shell.
    for x, rotation in ((-10, reverse_turn), (10, turn)):
        model.add('3660b', color='yellow', pose=move(x, -24, 100) @ rotation)
    model.add('3010', color='yellow', pose=move(0, -24, 210))
    for x in (-30, 30):
        model.add('3460', color='red', pose=move(x, -32, 140) @ turn)
        model.add('3009', color='white', pose=move(x, -56, 120) @ turn)
    model.add('3001', color='white', pose=move(0, -56, 200))
    for x, rotation in ((-10, reverse_turn), (10, turn)):
        for stem, z in (('3037', 100), ('3037', 180)):
            model.add(stem, color='white', pose=move(x, -80, z) @ rotation)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
