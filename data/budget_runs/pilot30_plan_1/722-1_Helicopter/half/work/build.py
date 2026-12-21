"""A reduced red helicopter built solely from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('reduced_helicopter')

    def put(stem, x, y, z, color='red', turn=0):
        return m.add(stem, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # Wide cabin with a continuous transparent nose and roof.
    put('3036', 0, 0, 0)
    for z in (-40, 0, 40):
        put('3678a', -50, -48, z, 'trans clear', -90)
    put('3939', -10, -72, 0, 'trans clear', -90)
    put('3939', 10, -72, 0, 'trans clear', 90)
    for y in (-24, -48):
        put('3001', 40, y, 0, turn=-90)
    for z in (-50, 50):
        put('3010p04', 20, -24, z, 'light grey', 180 if z > 0 else 0)
        put('3010', 20, -48, z)
    put('3004', 70, -48, 0, turn=-90)
    put('3747a', 70, -24, 0, turn=90)

    # Tapered rear cheeks restore the broad cabin-to-boom transition.
    for z in (-40, 40):
        put('3660b', 70, -24, z, turn=90)
        put('3039', 70, -48, z, turn=90)

    # Two narrow parallel beams make the long tail.
    for z in (-10, 10):
        put('3008', 160, -48, z)
    put('3020', 100, -56, 0)
    put('3020', 180, -56, 0)
    put('3022', 240, -56, 0)
    put('3004', 250, -80, 0, turn=-90)
    put('3298', 230, -80, 0, turn=-90)
    put('3024', 250, -88, -10, 'trans yellow')
    put('3020', 220, -24, -20, turn=-90)
    put('3665a', 230, -16, -10, turn=-90)

    # A stud-seated tail rotor keeps this legacy propeller firmly connected.
    tail_pedestal = put('3023b', 240, -88, 10)
    m.attach('3461', to=tail_pedestal.stud[0], by=('hole', 9),
             orient=ID, color='yellow')

    # Raised engine fairing, with a stud-mounted yellow main hub.
    put('3666', 10, -80, 0, turn=-90)
    put('3020', 40, -88, 0)
    tower = put('3003', 20, -112, 0)
    put('3298', 50, -112, 0, turn=90)
    hub = m.attach('3461', to=tower.stud[0], by=('hole', 9),
                   orient=spin(UP, 30), color='yellow')
    rotor = Assembly('main_blades')
    # Broad roots taper into long single-stud outer blades.
    for sign in (-1, 1):
        rotor.add('3795', color='red', pose=move(sign * 70, -28, 10))
        rotor.add('3460', color='red', pose=move(sign * 170, -36, 0))
        rotor.add('3023b', color='light grey', pose=move(sign * 230, -44, 0))
    m.add(rotor, pose=hub.pose)

    # Four angled legs and two long skids.
    for z in (-70, 70):
        for x in (-30, 30):
            put('3040a', x, 8, -50 if z < 0 else 50,
                'light grey', 0 if z < 0 else 180)
            put('3005', x, 32, z)
        put('3008', 0, 56, z)
        put('3666', 20, 80, z, 'light grey')
        put('3665a', -90, 56, z, turn=-90)
        put('3023b', -80, 48, z)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
