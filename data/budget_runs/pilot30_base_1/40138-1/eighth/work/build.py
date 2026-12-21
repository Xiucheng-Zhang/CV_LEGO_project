"""A compact Christmas train, built from 27 pieces of the original set."""
from brickagent import Assembly, ID, UP, at, move, spin


def build():
    train = Assembly('Christmas train miniature')
    along = spin(UP, 90)
    # Two red decks are tied together by the long white running board.
    front = train.add('3795', color='red', pose=move(0, 0, -60) @ along)
    rear = train.add('3795', color='red', pose=move(0, 0, 60) @ along)
    spine = train.add('3034', color='white', pose=move(0, -8, 0) @ along)
    for z in (-100, -20, 100):
        deck = front if z < 0 else rear
        axle = train.attach('4600', to=deck.hole.near((-10, 8, z-10)),
                            by=('stud', 0), orient=ID, color='black')
        for i in range(2):
            train.attach('93595', to=axle.hinge[i], by=('hinge', 0), color='black')
    # Clear red-framed cab and coach windows, with green arched roofs.
    for z, deck in ((-40, spine), (100, rear)):
        walls = []
        for x in (-10, 10):
            wall = train.attach('60592c01', to=deck.stud.near((x, 0, z-10)),
                                by=('hole', 0), orient=along, color='red')
            walls.append(wall)
        train.attach('88930', to=walls[0].open[0], by=('hole', 2),
                     orient=ID, color='dark green')
    # A gold circular smokebox and a tall red chimney define the engine.
    boiler = train.attach('3003', to=front.stud.near((-10, 0, -110)),
                          by=('hole', 0), orient=ID, color='red')
    bracket = train.attach('99780', to=boiler.stud[0], by=('hole', 0),
                           orient=ID, color='red')
    face = train.attach('18674', to=bracket.open[0], by=('hole', 1),
                        orient=spin((1, 0, 0), 90), color='white')
    train.attach('4740', to=face.open[0], by=('tube', 0),
                 orient=spin((1, 0, 0), 90), color='pearl gold')
    jumper = train.attach('15573', to=boiler.stud[1], by=('hole', 0),
                          orient=ID, color='red')
    train.attach('3062b', to=jumper.open[0], by=('tube', 0), orient=ID, color='red')
    # Low green cargo walls and a little pink sweet between the two cabs.
    for x in (-10, 10):
        train.attach('6191', to=spine.stud.near((x, -8, 10)),
                     by=('hole', 0), orient=along, color='dark green')
    train.attach('15470', to=spine.stud.near((10, -8, -10)),
                 by=('tube', 0), orient=ID, color='bright pink')
    return train


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
