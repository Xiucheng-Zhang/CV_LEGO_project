"""A compact three-axle interpretation of the red tractor and low trailer."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('reduced_truck_and_trailer')
    along = spin(UP, 90)
    chassis = model.add('3035', pose=move(0, 0, 20) @ along, color='black')
    drawbar = model.attach('3460', to=chassis.stud.near((-10, 0, 90)),
                           by=('hole', 0), orient=along, color='red')
    # The overlapping drawbar joins both decks into one rigid object.
    trailer = model.attach('3029', to=drawbar.hole.near((-10, 0, 190)),
                           by=('stud', 2), orient=along, color='black')
    for deck, z in ((chassis, -20), (chassis, 80), (trailer, 360)):
        axle = model.attach('6249', to=deck.hole.near((-30, 8, z-10)),
                            by=('stud', 0), orient=ID, color='dark bluish grey')
        for side in (0, 1):
            rim = model.attach('51377', to=axle.pin[side], by=('socket', 0),
                               orient=spin(UP, 90 if side else -90), color='metallic silver')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Two transverse bricks support the broad cab above the front wheels.
    supports = []
    for z in (-50, 10):
        supports.append(model.attach('3010', to=chassis.stud.near((-30, 0, z)),
                                      by=('hole', 0), orient=ID, color='red'))
    floor = model.attach('3032', to=supports[0].stud[0],
                         by=('hole', 4), orient=ID, color='red')
    screen = model.attach('4176', to=floor.stud.near((-50, -32, -50)),
                          by=('hole', 0), orient=ID, color='trans brown')
    roof = model.attach('3032', to=screen.open[0], by=('hole', 1), orient=ID, color='red')
    model.attach('45677', to=roof.stud.near((-10, -88, -50)),
                 by=('hole', 5), orient=ID, color='red')
    # A sideways plate closes the cab with a single large red surface.
    back_mount = model.attach('2436a', to=floor.stud.near((10, -32, 10)),
                              by=('hole', 0), orient=spin(UP, 180), color='red')
    model.attach('3032', to=back_mount.open[0], by=('hole', 19),
                 orient=spin((1, 0, 0), -90), color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
