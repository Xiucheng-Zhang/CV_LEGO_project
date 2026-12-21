"""A compact 28-piece version of the classic cargo ship."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact cargo ship')

    # Staggered seams make the long hull one rigid assembly.
    for x in (-140, -60, 20, 100):
        model.add('3001', color='yellow', pose=move(x, 0, 0))
    model.add('3003', color='yellow', pose=move(160, 0, 0))
    deck = []
    for x in (-80, 80):
        deck.append(model.add('3034', color='red', pose=move(x, -8, 0)))

    model.attach('3001', color='blue', to=deck[0].stud[0],
                 by=('hole', 2), orient=spin(UP, 90))
    winch = model.add('3137c05', color='black',
                      pose=move(-100, -32, 0) @ spin(UP, 90))

    # The mast retains the broad crossbar and its two red navigation lights.
    support = winch
    for level in range(7):
        stem = '3010' if level == 4 else '3004'
        mast = model.attach(stem, color='yellow',
                            to=support.stud.near((-100, -32 - level * 24, -10)),
                            by=('hole', 1 if stem == '3010' else 0),
                            orient=spin(UP, 90))
        if level == 4:
            for z in (-30, 30):
                model.attach('3005', color='red',
                             to=mast.stud.near((-100, -152, z)),
                             by=('hole', 0), orient=ID)
        support = mast

    # White lower cabin, red ledges, and a continuous clear wheelhouse band.
    lower = model.add('3001', color='white', pose=move(100, -32, 0))
    upper = model.attach('3001', color='white', to=lower.stud[0],
                         by=('hole', 0), orient=ID)
    ledge = model.attach('3020', color='red', to=upper.stud[0],
                         by=('hole', 0), orient=ID)
    for z in (-10, 10):
        model.add('3004', color='trans clear', pose=move(100, -88, z))
    for x in (70, 130):
        model.add('3004', color='trans clear',
                  pose=move(x, -88, 0) @ spin(UP, 90))
    roof = model.add('3020', color='red', pose=move(100, -96, 0))
    model.attach('3005', color='blue', to=roof.stud[-1],
                 by=('hole', 0), orient=ID)
    model.add('3299', color='red', pose=move(0, -32, 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    ship = build()
    check(ship)
    ship.write('model.mpd')
