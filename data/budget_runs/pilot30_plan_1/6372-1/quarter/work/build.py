from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Garden townhouse')
    placed = []

    def put(stem, color, x, y, z, turn=0):
        # Seat each new part on an existing stud at the planned grid position.
        orient = spin(UP, turn) if turn else ID
        pose = move(x, y, z) @ orient
        source = Assembly('placement_probe').add(stem, pose=pose)
        for kind in ('hole', 'tube'):
            for index, hole in enumerate(getattr(source, kind)):
                for previous in reversed(placed):
                    for studkind in ('stud', 'open'):
                        for stud in getattr(previous, studkind):
                            if sum((a-b)**2 for a,b in zip(hole.at, stud.at)) < 0.001:
                                item = model.attach(stem, color=color, to=stud,
                                                    by=(kind, index), orient=orient)
                                placed.append(item)
                                return item
        raise ValueError(f'No support for {stem} at {(x,y,z)}')

    base = model.add('3857', color='green')
    placed.append(base)
    # Ground floor: two full-height glazed panels and blue side walls.
    for x in (-40, 40):
        put('4347c01', 'yellow', x, -120, -10)
    for level in range(1, 6):
        put('3009', 'blue', -90, -24*level, 40, 90)
        put('3010', 'blue', 90, -24*level, 20, 90)
    put('3028', 'blue', 0, -128, 40)

    # Recessed upstairs windows and side cheeks.
    for x in (-40, 0, 40):
        put('3081bc01', 'yellow', x, -176, 10, 180)
    for x in (-70, 70):
        for y in (-152, -176):
            put('3622', 'blue', x, y, 30, 90)
    for x in (-40, 40):
        put('3297', 'red', x, -152, -10)
        for y, z in ((-200, 50), (-224, 90), (-248, 130)):
            put('3297', 'red', x, y, z)
    put('3299', 'red', -40, -272, 140)
    put('3300', 'red', 20, -272, 140)
    # Chimney substitutes for the right end of the ridge.
    put('3003', 'red', 60, -272, 140)
    put('3003', 'red', 60, -296, 140)
    for x in (50, 70):
        put('3062b', 'black', x, -320, 130)

    # Single-story entry wing, with the original hinged glazed door.
    put('3861c', 'yellow', -150, -120, -10, 90)
    for level in range(1, 6):
        put('3622', 'blue', -230, -24*level, 10, 90)
    put('3033', 'red', -220, -128, 40)

    # Patio, parasol, and mailbox all connect to the common lawn.
    put('3003', 'white', 200, -24, -20)
    put('3020', 'white', 200, -32, -20)
    put('4079', 'white', 140, -8, -20, 90)
    put('4079', 'white', 260, -8, -20, -90)
    put('3008', 'blue', 240, -24, 130)
    put('3008', 'blue', 240, -48, 130)
    pole = put('3957a', 'light grey', 290, -56, 130)
    model.attach('3960p04', color='white', to=pole.bar[0],
                 by=('cross', 0), orient=ID, slide=40)
    put('3022', 'black', -260, -8, -100)
    mailbox = put('4345ap03', 'yellow', -260, -56, -100)
    model.attach('4346p03', color='yellow', to=mailbox.hinge[0],
                 by=('hinge', 0), orient=ID)
    for x in (-130, 90):
        put('3741a', 'green', x, -12, -110)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
