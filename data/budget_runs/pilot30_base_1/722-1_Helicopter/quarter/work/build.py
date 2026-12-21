"""A compact 29-piece version of the classic red helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Reduced helicopter')
    def put(part, xyz, color='red', angle=0):
        return m.add(part, pose=move(*xyz) @ spin(UP, angle), color=color)

    # Broad cabin floor, two raised landing runners.
    floor = put('3036', (0, 0, 0))
    for z in (-50, 50):
        put('3004', (0, 8, z))
        put('3008', (0, 32, z))

    # Transparent nose and two-piece canopy.
    for z in (-40, 0, 40):
        put('3678a', (-50, -48, z), 'trans clear', -90)
    for y in (-24, -48):
        put('3001', (60, y, 0), angle=90)
    for z in (-50, 50):
        put('3010p04', (40, -24, z), 'light grey', 180 if z == 50 else 0)
        put('3010', (40, -48, z))
    put('3939', (-10, -72, 0), 'trans clear', -90)
    put('3939', (10, -72, 0), 'trans clear', 90)

    # A pair of long bricks makes the tail boom; a plate ties it to the cabin.
    for z in (-10, 10):
        put('3008', (160, -48, z))
    bridge = put('3020', (100, -56, 0))
    tail = put('3004', (230, -72, 0), angle=90)
    put('3298', (210, -72, 0), angle=-90)
    tail_rotor = m.attach('3461', to=tail.stud[0], by=('hole', 9),
                          orient=ID, color='yellow')
    m.attach('3024', to=tail_rotor.stud[7], by=('hole', 0), orient=ID, color='trans yellow')

    # Raised rotor, with overlapped plates forming two long red blades.
    mast = put('3003', (80, -80, 0))
    rotor = m.attach('3461', to=mast.stud[0], by=('hole', 9),
                     orient=spin(UP, 30), color='yellow')
    for side, anchor, hole in ((-1, 0, 10), (1, 7, 0)):
        blade = m.attach('3795', to=rotor.stud[anchor], by=('hole', hole),
                         orient=spin(UP, 30), color='red')
        m.attach('3460', to=blade.stud[0 if side < 0 else 10],
                 by=('hole', 6 if side < 0 else 1),
                 orient=spin(UP, 30), color='red')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
