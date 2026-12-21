"""Compact reconstruction of the classic cargo ship, using 28 stock pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    ship = Assembly('Compact ship')
    quarter = spin(UP, 90)

    # A narrow yellow keel and overlapping red deck tie the hull together.
    keel = []
    for x in (-100, -20, 60, 140):
        keel.append(ship.add('3001', pose=move(x, 0, 0), color='yellow'))
    decks = []
    for x, support in ((-80, keel[0]), (80, keel[2])):
        decks.append(ship.attach('3034', to=support.stud[0], by=('hole', 2), orient=ID, color='red'))

    rails = []
    for z in (-10, 10):
        rails.append(ship.attach('3008', to=decks[0].stud.near((-150,-8,z)), by=('hole', 0), orient=ID, color='red'))
        rails.append(ship.attach('3009', to=decks[1].stud.near((10,-8,z)), by=('hole', 0), orient=ID, color='red'))

    bow = ship.attach('3001', to=rails[0].stud[0], by=('hole', 0), orient=ID, color='blue')
    winch = ship.attach('3137c05', to=bow.stud.near((-110,-56,-10)), by=('hole', 0), orient=quarter, color='black')

    ship.attach('3137c05', to=bow.stud.near((-150,-56,-10)), by=('hole', 0), orient=quarter, color='black')

    # The mast has a red-tipped crossbar and a yellow cap.
    mast = ship.attach('3004', to=winch.stud.near((-90,-80,-10)), by=('hole', 0), orient=quarter, color='yellow')
    for _ in range(1):
        mast = ship.attach('3004', to=mast.stud[0], by=('hole', 0), orient=quarter, color='yellow')
    crossbar = ship.attach('3010', to=mast.stud[0], by=('hole', 1), orient=quarter, color='yellow')
    for i in (0, 3):
        ship.attach('3005', to=crossbar.stud[i], by=('hole', 0), orient=ID, color='red')
    cap = ship.attach('3004', to=crossbar.stud[1], by=('hole', 0), orient=quarter, color='yellow')
    ship.attach('3004', to=cap.stud[0], by=('hole', 0), orient=quarter, color='yellow')

    # White accommodation block, red bridge sill, glazing, and roof.
    cabin = ship.attach('3001', to=rails[1].stud[4], by=('hole', 0), orient=ID, color='white')
    cabin = ship.attach('3001', to=cabin.stud[0], by=('hole', 0), orient=ID, color='white')
    sill = ship.attach('3001', to=cabin.stud[0], by=('hole', 0), orient=ID, color='red')
    windows = []
    for i in (0, 4):
        windows.append(ship.attach('3004', to=sill.stud[i], by=('hole', 0), orient=quarter, color='trans clear'))
    roof = ship.attach('3020', to=windows[0].stud[0], by=('hole', 0), orient=ID, color='red')
    ship.attach('3005', to=roof.stud[-1], by=('hole', 0), orient=ID, color='blue')
    ship.attach('3299', to=rails[0].stud[4], by=('hole', 0), orient=ID, color='red')
    return ship


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
