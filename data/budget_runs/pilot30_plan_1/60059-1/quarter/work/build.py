"""A compact six-wheel logging truck using 46 original inventory pieces."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('compact_logging_truck')
    along = spin(UP, 90)
    rails = [m.add('2465', color='black', pose=move(x, -24, 0) @ along)
             for x in (-10, 10)]

    # Six individual wheel mounts seat beneath the two longitudinal rails.
    for z in (-120, 60, 120):
        for side, rail in zip((-1, 1), rails):
            orient = ID if side == 1 else spin(UP, 180)
            target = rail.hole.near((side * 10, 0, z - side * 10))
            mount = m.attach('4488', to=target, by=('stud', 0),
                             orient=orient, color='black')
            rim = m.attach('6014a', to=mount.hinge[0], by=('hinge', 0),
                           color='light bluish grey')
            m.attach('87697', to=rim.fixed[0], by=('fixed', 0),
                     color='rubber black')

    # Plates bridge both rails; their shared stud grid also closes the frame.
    bed = m.attach('3832', to=rails[1].stud.near((10, -24, -30)),
                   by=('hole', 0), orient=along, color='dark bluish grey')
    # The longitudinal bed has its centre at z=60.
    for z in (-10, 90):
        beam = m.attach('3666', to=bed.stud.near((-10, -32, z)),
                        by=('hole', 2), orient=ID, color='green')
        for side in (-1, 1):
            m.attach('87617', to=beam.stud[0 if side == -1 else 5],
                     by=('tube', 0), orient=spin(UP, -side * 90), color='black')

    floor = m.attach('3032', to=rails[0].stud.near((-10, -24, -130)),
                     by=('hole', 8), orient=ID, color='green')
    lower = m.attach('87609', to=floor.stud.near((-10, -32, -130)),
                     by=('hole', 4), orient=ID, color='green')
    upper = m.attach('87609', to=lower.stud[1], by=('hole', 4),
                     orient=ID, color='green')
    glass = m.attach('4176', to=upper.stud[5], by=('hole', 0),
                     orient=ID, color='trans clear')
    for side in (-1, 1):
        m.attach('87544', to=floor.stud.near((side * 50, -32, -70)),
                 by=('hole', 0 if side == -1 else 1),
                 orient=spin(UP, -side * 90), color='green')
    m.attach('52031', to=glass.open[1], by=('hole', 7),
             orient=ID, color='green')

    # Rear pedestal and axle-mounted toothed boom joint.
    lower_post = m.attach('3941', to=bed.stud.near((-10, -32, 150)),
                          by=('hole', 0), orient=ID, color='yellow')
    upper_post = m.attach('3941', to=lower_post.stud[0], by=('hole', 0),
                          orient=ID, color='yellow')
    axle = m.attach('32062', to=upper_post.cross[0], by=('axle', 0),
                    orient=spin((0, 0, 1), 90), slide=20, color='red')
    pivot = m.attach('30552', to=axle.axle[0], by=('cross', 0),
                     orient=spin((1, 0, 0), -90), slide=15, color='black')
    diagonal = spin((1, 0, 0), -60) @ spin(UP, -90)
    boom = m.attach('30387', to=pivot.hinge[0], by=('hinge', 1),
                    orient=diagonal, color='yellow')
    forearm = m.attach('30387', to=boom.hinge[0], by=('hinge', 1),
                       orient=spin(UP, -90), color='yellow')
    wrist = m.attach('30396', to=forearm.hinge[0], by=('hinge', 0),
                     orient=spin((1, 0, 0), -90), color='yellow')
    grab = m.attach('92280', to=wrist.open[1], by=('hole', 0),
                    orient=spin((1, 0, 0), 90) @ spin(UP, -90),
                    color='light bluish grey')
    bar = m.attach('30374', to=grab.clip[0], by=('bar', 0),
                   orient=spin((0, 0, 1), -90), color='yellow')
    for offset, reverse in ((-32, True), (-16, False), (32, True)):
        orient = (spin((1, 0, 0), -31) @ spin(UP, 180)
                  if reverse else spin((1, 0, 0), -10))
        m.attach('92220', to=bar.bar[0], by=('clip', 0),
                 orient=orient, slide=offset, color='yellow')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
