from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Christmas train miniature')
    along = spin(UP, 90)
    front = spin((1, 0, 0), 90)
    spine = model.add('3034', color='white', pose=along)

    # Three red decks share a rigid white underframe.
    engine = model.attach('3031', to=spine.stud.near((-10, 0, -70)),
                          by=('hole', 6), orient=ID, color='red')
    wagon = model.attach('3020', to=spine.stud.near((10, 0, -30)),
                         by=('hole', 0), orient=along, color='red')
    caboose = model.attach('3031', to=spine.stud.near((-10, 0, 70)),
                           by=('hole', 5), orient=ID, color='red')
    for z in (-60, 0, 60):
        axle = model.attach('4600', to=spine.hole.near((-10, 8, z - 10)),
                            by=('stud', 0), orient=ID, color='black')
        for side in (0, 1):
            model.attach('93595', to=axle.hinge[side],
                         by=('hinge', 0), color='black')

    # Horizontal cylindrical boiler, with the chimney bracket at its front.
    mount = model.attach('99207', to=engine.stud.near((-10, -8, -90)),
                         by=('hole', 0), orient=ID, color='black')
    boiler = model.attach('6143', to=mount.open[0], by=('hole', 0),
                          orient=front, color='red')
    chimney_mount = model.attach('99780', to=boiler.stud[3], by=('hole', 0),
                                 orient=front @ spin(UP, 180), color='red')
    model.attach('3062b', to=chimney_mount.open[0], by=('tube', 0),
                 orient=ID, color='red')
    nose = model.attach('18674', to=chimney_mount.stud[1], by=('hole', 1),
                        orient=front, color='white')
    model.attach('4740', to=nose.open[0], by=('tube', 0),
                 orient=front, color='pearl gold')
    cab = model.attach('60592c01', to=engine.stud.near((10, -8, -70)),
                       by=('hole', 0), orient=along, color='red')
    model.attach('88930', to=cab.open[0], by=('hole', 4),
                 orient=ID, color='dark green')

    # A low green cover leaves the pink confection exposed beside it.
    model.attach('15068', to=wagon.stud.near((-10, -8, -30)),
                 by=('hole', 2), orient=ID, color='dark green')
    model.attach('15470', to=wagon.stud.near((-10, -8, 10)),
                 by=('tube', 0), orient=ID, color='bright pink')

    # Two glazed sides and a gold end balcony identify the caboose.
    windows = []
    for x in (-30, 30):
        windows.append(model.attach('60592c01',
                       to=caboose.stud.near((x, -8, 50)),
                       by=('hole', 0), orient=along, color='red'))
    model.attach('88930', to=windows[0].open[0], by=('hole', 0),
                 orient=ID, color='dark green')
    model.attach('3633', to=caboose.stud.near((-30, -8, 110)),
                 by=('hole', 4), orient=ID, color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
