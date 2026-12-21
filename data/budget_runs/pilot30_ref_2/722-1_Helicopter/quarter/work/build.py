"""A 29-piece interpretation of the classic red helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced helicopter')
    def put(stem, x, y, z, color='red', angle=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Broad cabin floor, with two raised, parallel landing skids.
    floor = put('3036', 0, 0, 0)
    for z in (-50, 50):
        put('3004', 10, 8, z * 1.2, angle=90)
        put('3008', 0, 32, z * 1.4)

    # Three tall transparent slopes form the rounded six-stud-wide nose.
    for z in (-40, 0, 40):
        put('3678a', -50, -48, z, 'trans clear', -90)
    put('3939', -10, -72, 0, 'trans clear', -90)
    for y in (-24, -48):
        put('3001', 40, y, 0, angle=-90)
    for z in (-50, 50):
        put('3010p04', 20, -24, z, 'light grey', 180 if z > 0 else 0)
        put('3010', 20, -48, z)

    # A bridge overlaps the body and the two long tail-boom bricks.
    bridge = put('3020', 80, -56, 0)
    for z in (-10, 10):
        put('3008', 180, -80, z)
    put('3298', 230, -104, 0, angle=-90)
    tail_cap = put('3004', 250, -104, 0, angle=90)
    model.attach('3461', to=tail_cap.stud[0], by=('hole', 9),
                 orient=ID, color='yellow')
    put('3665a', 250, -56, -10, angle=-90)

    # Raised mast and long, slightly swept two-blade main rotor.
    mast = put('3003', 60, -80, 0)
    spindle = model.attach('3298', to=mast.stud[0], by=('hole', 1),
                           orient=spin(UP, 90), color='red')
    rotor_angle = spin(UP, 30)
    hub = model.attach('3461', to=spindle.stud[0], by=('hole', 9),
                       orient=rotor_angle, color='yellow')
    left = model.attach('3795', to=hub.stud[1], by=('hole', 11),
                        orient=rotor_angle, color='red')
    right = model.attach('3795', to=hub.stud[6], by=('hole', 0),
                         orient=rotor_angle, color='red')
    model.attach('3460', to=left.stud[1], by=('hole', 7),
                 orient=rotor_angle, color='red')
    model.attach('3460', to=right.stud[10], by=('hole', 0),
                 orient=rotor_angle, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
