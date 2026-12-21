"""A compact Spy-Trak retaining the wheels, canopy and police compartment."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Spy-Trak reduced')
    def put(part, xyz, color='black', rotation=ID):
        return m.add(part, color=color, pose=move(*xyz) @ rotation)

    # Two broad axle decks and a single longitudinal chassis beam.
    put('3032', (0, -8, -100), 'blue')
    put('3032', (0, -8, 100))
    put('3034', (0, -16, 0), rotation=spin(UP, 90))
    for z, c in [(-100, 'black'), (100, 'blue')]:
        for side in [-1, 1]:
            mount = put('2444', (side * 60, 0, z), c,
                        ID if side == 1 else spin(UP, 180))
            pin = m.attach('3673', to=mount.socket[0], by=('pin', 0),
                           orient=ID if side == 1 else spin(UP, 180),
                           color='light grey')
            m.attach('2515a', to=pin.pin[1], by=('socket', 0),
                     orient=spin(UP, 90 * side), color='black')

    # The recessed cockpit floor also supports the blue cabin and red canopy.
    put('4732', (0, -40, -160), rotation=spin(UP, 180))
    put('3001', (0, -64, -100), 'blue')
    put('3037', (0, -88, -110), 'blue', spin(UP, 180))
    hinge = put('4315', (0, -96, -110))
    m.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    # A sideways-built cage keeps the printed panels horizontal and the four
    # translucent rails along its roof.  A bar and clip tie it to the chassis.
    pod = Assembly('police compartment')
    def pp(part, xyz, color='black', rotation=ID):
        return pod.add(part, color=color, pose=move(*xyz) @ rotation)
    back = pp('4854', (0, 0, 0), 'blue')
    for side, panel in [(1, '2362ap53'), (-1, '2362ap54')]:
        pp('3004', (side * 30, -8, 0), 'blue', spin(UP, 90))
        pp(panel, (side * 30, -80, 0), rotation=spin(UP, -side * 90))
    pp('3020', (0, -88, 0), 'blue')
    for x in [-30, -10, 10, 30]:
        pod.attach('3957a', to=back.open.near((x, 0, -30)),
                   by=('tube', 0), orient=ID, color='trans red')
    latch = pp('4623', (0, -8, 30), rotation=spin(UP, 180))
    put('3700', (-40, -32, 130))
    clip = put('4081b', (-30, -40, 130), 'blue', spin(UP, 90))
    pod_rotation = spin((1, 0, 0), 90) @ spin(UP, 180)
    m.attach(pod, to=clip.clip[0], by=latch.bar[0], orient=pod_rotation, slide=-8)

    # Printed shoulders preserve the recognizable police markings in the waist.
    for side in [-1, 1]:
        put('3298p53', (side * 10, -40, 0), rotation=spin(UP, side * 90))
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
