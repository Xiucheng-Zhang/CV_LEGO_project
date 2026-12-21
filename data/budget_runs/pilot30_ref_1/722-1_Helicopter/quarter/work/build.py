"""A 29-piece version of the classic red rescue helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('helicopter')

    def put(part, x, y, z, rotation=ID, color='red'):
        return model.add(part, pose=move(x, y, z) @ rotation, color=color)

    # Broad cabin floor and two continuous landing skids.
    put('3036', 0, 0, 0)
    for z in (-50, 50):
        put('3004', 0, 8, z)
        put('3008', 0, 32, z)

    across = spin(UP, -90)
    for z in (-40, 0, 40):
        put('3678a', -70, -48, z, across, 'trans clear')
    for y in (-24, -48):
        put('3001', 60, y, 0, across)
    for z in (-50, 50):
        put('3010p04', 20, -24, z, ID if z < 0 else spin(UP, 180), 'light grey')
    for z in (-50, 50):
        put('3010', 20, -48, z)
    put('3939', -30, -72, 0, across, 'trans clear')
    put('3939', -10, -72, 0, spin(UP, 90), 'trans clear')

    # A wide bridge ties the cabin, mast, and two long boom bricks together.
    put('3020', 100, -56, 0)
    for z in (-10, 10):
        put('3008', 200, -80, z)
    put('3003', 60, -80, 0)
    put('3298', 50, -104, 0, spin(UP, 90))
    mast = put('3005', 50, -128, -10)

    # The yellow hub carries long blades assembled from four plates.
    angle = spin(UP, 30)
    hub = model.attach('3461', to=mast.stud[0], by=('hole', 9), orient=angle, color='yellow')
    for side, stud_index, hole_index in ((-1, 0, 7), (1, 7, 0)):
        blade = model.attach('3460', to=hub.stud[stud_index], by=('hole', hole_index), orient=angle, color='red')
        # The broad outer blade overlaps its inner spar by two studs.
        target = blade.hole[0 if side < 0 else 7]
        model.attach('3795', to=target, by=('stud', 8 if side < 0 else 2), orient=angle, color='red')

    tail = put('3298', 270, -104, 0, across)
    model.attach('3461', to=tail.stud[0], by=('hole', 9), orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    helicopter = build()
    check(helicopter)
    helicopter.write('model.mpd')
