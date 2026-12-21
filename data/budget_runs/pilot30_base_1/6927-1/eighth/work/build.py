from brickagent import Assembly, ID, UP, move, spin, check, connections


def build():
    model = Assembly('Compact space survey rover')
    along = spin(UP, 90)
    left = model.add('3895', pose=move(-50, 0, 0) @ along, color='black')
    deck = model.attach('3666', to=left.open.near((-50, 0, -50)),
                        by=('hole', 0), orient=ID, color='white')
    right = model.add('3895', pose=move(50, 0, 0) @ along, color='black')
    for beam, side in ((left, -1), (right, 1)):
        for z in (-100, 80):
            pin = model.attach('3749', to=beam.socket.near((side*50, 10, z)),
                               by=('pin', 0), orient=ID if side == 1 else spin(UP, 180),
                               color='light grey')
            model.attach('3482', to=pin.axle[0], by=('cross', 0),
                         orient=along, slide=-1.25, color='light grey')
    floor = model.attach('3036', to=left.open.near((-50, 0, -10)),
                         by=('hole', 5), orient=along, color='blue')
    # Side window frames supply the cabin walls in just two pieces.
    windows = []
    for x in (-50, 50):
        windows.append(model.attach('4033', to=floor.stud.near((x, -8, 30)),
                                    by=('hole', 0), orient=along, color='blue'))
    roof = model.attach('3036', to=windows[0].open[0], by=('hole', 17),
                        orient=along, color='trans yellow')
    nose = model.attach('3939', to=deck.stud.near((-50, -8, -50)),
                        by=('hole', 4), orient=ID, color='trans dark blue')
    # A single mast and a crossbar support both radar dishes.
    mount = model.attach('4070', to=roof.stud.near((-10, -88, 50)),
                         by=('hole', 1), orient=spin(UP, -90), color='light grey')
    upright = spin((0, 0, 1), -90)
    mast = model.attach('3710', to=mount.open[0], by=('hole', 0),
                        orient=upright, color='light grey')
    bar = model.attach('3034', to=mast.stud[3], by=('hole', 6),
                       orient=upright @ along, color='white')
    for i in (0, 12):
        model.attach('3960', to=bar.hole[i], by=('stud', 0), color='light grey')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    print('Components:', len(connections(model).components))
    model.write('model.mpd')
