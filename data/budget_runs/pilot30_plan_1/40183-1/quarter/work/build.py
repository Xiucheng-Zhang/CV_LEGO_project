from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly('Compact town hall')
    base = model.add('3036', color='black', pose=spin(UP, 90))

    def put(part, color, x, y, z, rotation=0):
        return model.add(part, color=color,
                         pose=at(x=x, y=y, z=z) @ spin(UP, rotation))

    # Two longitudinal gray foundation walls.
    for x in (-1.5, 1.5):
        put('3622', 'light bluish grey', x, -3, 1.5, 90)
        for z in (.5, 2.5):
            put('3005', 'tan', x, -6, z)
    for z in (.5, 2.5):
        put('3065', 'trans clear', 0, -6, z)
    for x in (-1, 1):
        put('3021', 'white', x, -7, 1.5, 90)

    for x in (-1.5, 1.5):
        put('3004', 'tan', x, -10, 1, 90)
    put('3065', 'trans clear', 0, -10, .5)
    put('3004', 'tan', 0, -10, 2.5)
    for x in (-1, 1):
        put('3021', 'white', x, -11, 1.5, 90)

    for x in (-1.5, 1.5):
        for z in (.5, 1.5, 2.5):
            put('54200', 'sand green', x, -11, z, -90 if x < 0 else 90)

    put('3003', 'tan', 0, -14, 2)
    holder = put('11211', 'tan', 0, -17, 1.5)
    put('3004', 'tan', 0, -17, 2.5)
    model.attach('4150p03', color='white', to=holder.open[0],
                 by=('hole', 2), orient=spin((1, 0, 0), 90))
    model.attach('30367b', color='light bluish grey',
                 to=holder.stud[0], by=('hole', 0), orient=ID)

    put('15332', 'white', 0, -7, -.5)
    put('3022', 'tan', 0, -1, -1)
    for x in (-1.5, 1.5):
        put('33320', 'dark bluish grey', x, 0, -1.5, -90 if x < 0 else 90)
    for x in (-2.5, 2.5):
        leaves = put('33291', 'bright green', x, -1, -.5)
        model.attach('6141', color='red', to=leaves.open[0],
                     by=('tube', 0), orient=ID)
    lawn = put('3023b', 'green', -2, -1, -3.5)
    model.attach('64644', color='black', to=lawn.stud[0],
                 by=('tube', 0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
