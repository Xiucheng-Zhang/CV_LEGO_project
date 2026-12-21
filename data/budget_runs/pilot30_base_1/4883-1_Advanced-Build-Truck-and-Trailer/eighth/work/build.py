"""A 26-piece cab-over tractor and long, open flatbed trailer."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced red truck and trailer')
    longitudinal = spin(UP, 90)

    # Two decks joined by a long narrow spine, leaving a visible trailer neck.
    truck = model.add('3032', color='red', pose=move(0, 0, 0) @ longitudinal)
    trailer = model.add('3029', color='black', pose=move(0, 0, 260) @ longitudinal)
    for x in (-10, 10):
        model.add('3460', color='red', pose=move(x, -8, 100) @ longitudinal)

    # Three complete axles; the same small tyres give a common ground plane.
    for deck, z in ((truck, -40), (truck, 40), (trailer, 320)):
        axle = model.attach('6249', to=deck.hole.near((-30, 8, z-10)),
                            by=('stud', 0), orient=ID, color='dark bluish grey')
        for side, turn in ((0, -90), (1, 90)):
            rim = model.attach('51377', to=axle.pin[side], by=('socket', 0),
                               orient=spin(UP, turn), color='metallic silver')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Broad red cab, with the original full-width tinted windscreen.
    front = model.attach('3010', to=truck.stud.near((-30, 0, -50)),
                         by=('hole', 0), orient=ID, color='red')
    # A red headboard marks the front of the open trailer bed.
    model.attach('3010', to=trailer.stud.near((-30, 0, 190)),
                 by=('hole', 0), orient=ID, color='red')
    floor = model.attach('3032', to=front.stud[0],
                         by=('hole', 4), orient=ID, color='red')
    glass = model.attach('4176', to=floor.stud.near((-50, -32, -50)),
                         by=('hole', 0), orient=ID, color='trans brown')
    roof = model.attach('3032', to=glass.open[0], by=('hole', 1), orient=ID, color='red')
    model.attach('43710', to=roof.stud.near((10, -88, 10)),
                 by=('hole', 3), orient=ID, color='red')
    model.attach('43711', to=roof.stud.near((-10, -88, 10)),
                 by=('hole', 5), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
