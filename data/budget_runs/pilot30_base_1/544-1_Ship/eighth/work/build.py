from brickagent import Assembly, ID, UP, spin


def build():
    """Fourteen-piece interpretation of the original striped cargo ship."""
    ship = Assembly('compact_ship')

    # Three yellow hull sections are tied together by two long red decks.
    middle = ship.add('3001', color='yellow')
    foredeck = ship.attach('3034', to=middle.stud[0], by=('hole', 12), orient=ID, color='red')
    aftdeck = ship.attach('3034', to=middle.stud[4], by=('hole', 0), orient=ID, color='red')
    ship.attach('3001', to=foredeck.hole[4], by=('stud', 0), orient=ID, color='yellow')
    ship.attach('3001', to=aftdeck.hole[4], by=('stud', 0), orient=ID, color='yellow')

    # Blue bow, black winch, and tall yellow mast with its transverse yard.
    bow = ship.attach('3002', to=foredeck.stud[0], by=('hole', 0), orient=ID, color='blue')
    winch = ship.attach('3137c05', to=bow.stud[2], by=('hole', 0), orient=spin(UP, 90), color='black')
    mast = ship.attach('3004', to=winch.stud[0], by=('hole', 0), orient=spin(UP, 90), color='yellow')
    mast = ship.attach('3004', to=mast.stud[0], by=('hole', 0), orient=spin(UP, 90), color='yellow')
    yard = ship.attach('3010', to=mast.stud[0], by=('hole', 1), orient=spin(UP, 90), color='yellow')
    ship.attach('3004', to=yard.stud[1], by=('hole', 0), orient=spin(UP, 90), color='yellow')

    # White stern deckhouse with clear bridge glazing and a broad red roof.
    cabin = ship.attach('3001', to=aftdeck.stud[8], by=('hole', 0), orient=ID, color='white')
    glass = ship.attach('3004', to=cabin.stud[2], by=('hole', 0), orient=spin(UP, 90), color='trans clear')
    ship.attach('3001', to=glass.stud[0], by=('hole', 2), orient=ID, color='red')
    return ship


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
