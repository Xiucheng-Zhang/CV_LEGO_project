from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_working_ship')
    quarter = spin(UP, 90)

    # Stagger the long deck plates against the hull bricks to join every seam.
    hull = [model.add('3001', pose=move(x, 0, 0), color='yellow')
            for x in (0, 80, 160, 240)]
    deck = [model.attach('3034', to=hull[i].stud[2], by=('hole', 0),
                         orient=ID, color='red') for i in (0, 2)]

    def deck_stud(x, z):
        return min((s for p in deck for s in p.stud),
                   key=lambda s: (s.at[0]-x)**2 + (s.at[2]-z)**2)

    # White stern cabin, red ledge, glazing, and projecting roof.
    cabin = model.attach('3001', to=deck_stud(250, -10), by=('hole', 0),
                         orient=ID, color='white')
    ledge = model.attach('3020', to=cabin.stud[0], by=('hole', 0),
                         orient=ID, color='red')
    windows = [model.attach('3004', to=ledge.stud[i], by=('hole', 0),
                           orient=ID, color='trans clear') for i in (2, 3)]
    roof = model.attach('3020', to=windows[0].stud[0], by=('hole', 2),
                        orient=ID, color='red')
    model.attach('3005', to=roof.stud[0], by=('hole', 0), orient=ID, color='blue')
    model.attach('3005', to=roof.stud[7], by=('hole', 0), orient=ID, color='red')

    # A broad blue bow bumper and a broad blue support for the drums.
    bow = model.attach('3001', to=deck_stud(30, -10), by=('hole', 2),
                       orient=quarter, color='blue')
    support = model.attach('3001', to=bow.stud.near((10, -32, -10)),
                           by=('hole', 2), orient=ID, color='blue')
    drums = []
    for x in (0, 40):
        # The original complete wheel units have a tiny asymmetry in their holes.
        drums.append(model.attach('3137c05', to=support.stud.near((x-10, -56, -10)),
                                  by=('hole', 0), orient=quarter, color='black'))

    mast = model.attach('3004', to=drums[0].stud.near((10, -80, -10)),
                        by=('hole', 0), orient=quarter, color='yellow')
    for _ in range(2):
        mast = model.attach('3004', to=mast.stud[0], by=('hole', 0),
                            orient=quarter, color='yellow')
    cross = model.attach('3010', to=mast.stud[0], by=('hole', 1),
                         orient=quarter, color='yellow')
    tip = model.attach('3004', to=cross.stud[1], by=('hole', 0), orient=quarter, color='yellow')
    model.attach('3004', to=tip.stud[0], by=('hole', 0), orient=quarter, color='yellow')
    for i in (0, 3):
        model.attach('3005', to=cross.stud[i], by=('hole', 0), orient=ID, color='red')

    for stem, x in (('3300', 50), ('3299', 110), ('3300', 210)):
        model.attach(stem, to=deck_stud(x, -10), by=('hole', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
