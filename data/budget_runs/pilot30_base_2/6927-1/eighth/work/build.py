from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_space_rover')
    # Two long rails retain the original rover's proportions.
    rails = []
    for x in (-50, 50):
        rails.append(model.add('3895', color='black',
                               pose=move(x, 0, 0) @ spin(UP, 90)))
    deck = model.attach('3034', to=rails[0].open.near((-50, 0, 10)),
                        by=('hole', 2), orient=ID, color='white')
    # Four exposed grey wheel hubs save the separate tyre pieces.
    for rail, side in zip(rails, (-1, 1)):
        for z in (-80, 80):
            pin = model.attach('3749', to=rail.socket.near((side*50, 10, z)),
                               by=('pin', 0),
                               orient=ID if side == 1 else spin(UP, 180),
                               color='light grey')
            model.attach('3482', to=pin.axle[0], by=('cross', 0),
                                 color='light grey', slide=-1.25)
    # Tall original window panels form the two sides of the laboratory.
    windows = []
    for x in (-50, 50):
        windows.append(model.attach('4033', to=deck.stud.near((x, -8, 10)),
                                    by=('hole', 0), orient=spin(UP, 90), color='blue'))
    roof = model.attach('3036', to=windows[0].open[0],
                        by=('hole', 7), orient=ID, color='trans yellow')
    for x in (-50, 50):
        lower = model.attach('4070', to=roof.stud.near((x, -88, -10)),
                             by=('hole', 1), orient=spin(UP, 180), color='light grey')
        mast = model.attach('3710', to=lower.hole[0], by=('stud', 0),
                            orient=spin((0, 0, 1), -90) @ spin((1, 0, 0), -90),
                            color='light grey')
        model.attach('3960', to=mast.hole[3], by=('stud', 0), color='light grey')
    model.attach('3939', to=rails[0].open.near((-50, 0, -30)),
                 by=('hole', 4), orient=ID, color='trans dark blue')
    return model


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
