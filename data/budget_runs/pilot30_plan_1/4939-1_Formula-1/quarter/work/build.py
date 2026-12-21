"""A 33-piece yellow Formula One car, using only the original inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Formula One — 33 pieces')
    lengthwise = spin(UP, 90)

    # Exact stud placements are selected by their position in the car frame.
    def above(stem, support, target, hole=0, orient=ID, color='yellow'):
        return model.attach(stem, to=support.stud.near(target),
                            by=('hole', hole), orient=orient, color=color)

    base = model.add('3035', pose=lengthwise, color='dark bluish grey')
    spine = above('2445', base, (10, 0, -70), hole=4,
                  orient=lengthwise, color='dark bluish grey')
    # Spine is centered at z=0; the transverse beams sit underneath it.
    for z in (-110, 110):
        beam = model.attach('3666', to=spine.hole.near((10, 0, z)),
                            by=('stud', 3), orient=ID, color='dark bluish grey')
        for x in (-50, 50):
            rot = spin(UP, 90 if x > 0 else -90)
            # Mounts extend toward the front from the supporting crossmember.
            mount = above('2458', beam, (x, 0, z),
                          hole=1 if x > 0 else 0, orient=rot,
                          color='light bluish grey')
            wheel = model.attach('55981', to=mount.pin[0],
                                 by=('socket', 0), orient=spin(UP, -90 if x > 0 else 90),
                                 slide=0, color='light bluish grey')
            model.attach('30648', to=wheel.fixed[0], by=('fixed', 0),
                         color='rubber black')

    nose = above('3034', spine, (10, -8, -110), hole=6,
                 orient=lengthwise)
    above('3298', nose, (-10, -16, -170), hole=0)
    front_wing = model.attach('3666', to=nose.hole.near((10, -8, -170)),
                              by=('stud', 3), orient=ID, color='yellow')
    for x in (-50, 50):
        above('54200', front_wing, (x, -8, -170))

    above('3068b', spine, (-10, -8, -10), color='dark red')
    for x in (-30, 30):
        wall = above('30414', base, (x, 0, -30),
                     orient=spin(UP, 90 if x > 0 else -90),
                     hole=0 if x > 0 else 3, color='dark bluish grey')
        above('41770' if x > 0 else '41769', wall, (x, -24, -30),
              hole=0 if x > 0 else 1)

    engine = above('3020', spine, (-10, -8, 30), hole=1, orient=lengthwise)
    for x in (-10, 10):
        above('50950', engine, (x, -16, 70), hole=3, orient=spin(UP, 180))

    pedestal = above('3010', spine, (-10, -8, 110), hole=1)
    handle = above('48336', pedestal, (-10, -32, 110),
                   hole=1, orient=spin(UP, 180), color='black')
    wing_rotation = spin((1, 0, 0), 45)
    clip = model.attach('6019', to=handle.bar[0], by=('clip', 0),
                        orient=wing_rotation, slide=10, color='yellow')
    model.attach('3795', to=clip.stud[0], by=('hole', 6),
                 orient=wing_rotation, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    car = build()
    check(car)
    car.write('model.mpd')
