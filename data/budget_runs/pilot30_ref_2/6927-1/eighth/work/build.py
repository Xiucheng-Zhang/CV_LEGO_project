from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact all-terrain communications rover')
    # Two chassis rails and four wheel rims.
    rails = []
    for x in (-50, 50):
        rail = model.add('3895', color='black', pose=move(x, 0, 60) @ spin(UP, 90))
        rails.append(rail)
        for z in (-20, 140):
            pin = model.attach('3749', color='light grey',
                to=rail.socket.near((x, 10, z)), by=('pin', 0),
                orient=ID if x > 0 else spin(UP, 180))
            model.attach('3482', color='light grey', to=pin.axle[0],
                by=('cross', 0), orient=spin(UP, -90 if x > 0 else 90), slide=-1.25)
    deck = model.attach('3034', color='white', to=rails[0].open.near((-50, 0, 10)),
        by=('hole', 2), orient=ID)
    # Tall blue window frames carry the large yellow roof.
    front = model.attach('4033', color='blue', to=deck.stud.near((-30, -8, 30)),
        by=('hole', 0), orient=ID)
    roof = model.attach('3036', color='trans yellow', to=front.open[0],
        by=('hole', 10), orient=spin(UP, 90))
    for x in (-50, 50):
        model.attach('4033', color='blue',
            to=roof.hole.near((x, -80, 50)), by=('open', 0),
            orient=spin(UP, 90))
    model.attach('4228', color='trans dark blue',
        to=deck.stud.near((-50, -8, 10)), by=('hole', 0), orient=ID)
    # One shared mast carries the two outward-facing radar dishes.
    mast = model.attach('3940b', color='black',
        to=roof.stud.near((-10, -88, 70)), by=('hole', 0), orient=ID)
    head = model.attach('4070', color='light grey',
        to=mast.open.near((10, -136, 70)), by=('hole', 1),
        orient=spin(UP, -90))
    rack = model.attach('3666', color='light grey', to=head.hole[0],
        by=('stud', 2), orient=spin((0, 0, 1), -90) @ spin(UP, 90))
    for end in (0, 5):
        model.attach('3960', color='light grey', to=rack.hole[end],
            by=('stud', 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
