"""A reduced First Order Stormtrooper portrait with a folding easel."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    panel = Assembly('Stormtrooper plaque')
    placed = []

    def put(part, color, x, y, z, angle=0):
        orientation = spin(UP, angle)
        pose = move(x, y, z) @ orientation
        # Use a coincident stud/hole pair to author each seated placement.
        for source_type, target_type in [('hole', 'stud'), ('stud', 'hole')]:
            for source in connectors(part, source_type):
                point = pose(source.at)
                for old in placed:
                    for target in getattr(old, target_type):
                        if sum((a-b)**2 for a,b in zip(point, target.at)) < 1e-8:
                            item = panel.attach(part, to=target, by=(source_type, source.index),
                                                orient=orientation, color=color)
                            placed.append(item)
                            return item
        item = panel.add(part, pose=pose, color=color)
        placed.append(item)
        return item

    # Two long rear rails tie the four large backing plates together.
    for x in [-110, 110]:
        put('2465', 'white', x, 8, -120, 90)
    for z in [0, -80, -160, -240]:
        put('3029', 'white', 0, 0, z)

    # Red crown corners, rounded white dome and broad brow.
    for x in [-40, 40]:
        put('3031', 'red', x, -8, 0)
    put('30565', 'white', -60, -16, 0, 180)
    put('30565', 'white', 60, -16, 0, 90)
    put('87079', 'white', 0, -16, 0, 90)
    put('3832', 'white', 0, -8, -60)

    # The visor and the raised, angular central face plate.
    for x in [-40, 40]:
        put('87079', 'black', x, -8, -100)
    put('3795', 'white', 0, -8, -140)
    put('43722', 'white', -30, -16, -120, -90)
    put('43723', 'white', 30, -16, -120, 90)

    # Dark cheek recesses, white jaw and narrow mouth vent.
    put('65426', 'black', -80, -8, -180)
    put('65429', 'black', 80, -8, -180)
    put('3795', 'white', 0, -8, -220)
    put('41769', 'white', -40, -16, -220, -90)
    put('41770', 'white', 40, -16, -220, 90)
    put('6636', 'black', 0, -8, -250)

    for x in [-100, 100]:
        put('26603', 'red', x, -8, -110, 90)
    for x in [-110, 110]:
        for z in [-190, -250]:
            put('63864', 'red', x, -8, z, 90)

    # Original paired-axle easel, attached directly beneath the backing.
    put('3710', 'light bluish grey', 0, 8, 10)
    arms = []
    for x in [-30, 30]:
        hinge = put('44301a', 'white', x, 16, 20, -90)
        arm = panel.attach('30553', to=hinge.hinge[0], by=('hinge', 0),
                           orient=spin((1, 0, 0), 45) @ spin(UP, 180), color='white')
        axle = panel.attach('23948', to=arm.cross[0], by=('axle', 0),
                            orient=spin((1, 0, 0), 45) @ spin(UP, -90),
                            slide=-100, color='light bluish grey')
        arms.append((arm, axle))
    # Feet are added below once the two long axles are in position.
    right = panel.attach('25214', to=arms[1][1].axle[0], by=('cross', 1),
                         orient=spin((1, 0, 0), 45), slide=-102, color='white')
    left = panel.attach('25214', to=arms[0][1].axle[0], by=('cross', 0),
                        orient=spin((1, 0, 0), 45) @ spin(UP, -90),
                        slide=-102, color='white')
    panel.attach('32062', to=right.cross[0], by=('axle', 0),
                 orient=spin((1, 0, 0), 45), slide=12, color='red')
    model = Assembly('First Order Stormtrooper - 39 pieces')
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
