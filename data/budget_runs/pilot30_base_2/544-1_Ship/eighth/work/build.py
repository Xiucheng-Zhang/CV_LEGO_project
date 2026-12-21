from brickagent import Assembly, ID, UP, at, spin


def build():
    """A compact cargo ship, using fourteen pieces from the original."""
    model = Assembly('compact_ship')
    # Yellow keel: ten studs long. The middle brick bridges the deck seam.
    keel_left = model.add('3001', pose=at(x=-3), color='yellow')
    keel_mid = model.add('3001', pose=at(x=1), color='yellow')
    model.add('3003', pose=at(x=4), color='yellow')
    deck = model.attach('3034', to=keel_left.stud[0], by=('hole', 2), orient=ID, color='red')
    stern = model.attach('3020', to=keel_mid.stud[6], by=('hole', 0), orient=ID, color='red')
    # The bow has the original blue raised deck and black winch wheels.
    bow = model.attach('3001', to=deck.stud[0], by=('hole', 0), orient=ID, color='blue')
    winch = model.attach('3137c05', to=bow.stud[4], by=('hole', 0), orient=spin(UP, 90), color='black')
    mast = model.attach('3004', to=winch.stud[0], by=('hole', 0), orient=spin(UP, 90), color='yellow')
    for _ in range(2):
        mast = model.attach('3004', to=mast.stud[0], by=('hole', 0), orient=spin(UP, 90), color='yellow')
    # White deckhouse, transparent bridge, and broad red roof.
    cabin = model.attach('3001', to=stern.stud[0], by=('hole', 0), orient=ID, color='white')
    glazing = model.attach('3004', to=cabin.stud[2], by=('hole', 0), orient=spin(UP, 90), color='trans clear')
    model.attach('3020', to=glazing.stud[0], by=('hole', 2), orient=ID, color='red')
    model.attach('3300', to=deck.stud[10], by=('hole', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    ship = build()
    check(ship)
    ship.write('model.mpd')
