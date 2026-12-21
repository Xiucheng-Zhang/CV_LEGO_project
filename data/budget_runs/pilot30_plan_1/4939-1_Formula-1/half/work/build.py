"""Reduced Formula 1 racer using only the original inventory."""
from brickagent import Assembly, ID, UP, at, move, spin


def build():
    m = Assembly('Yellow Formula 1')
    Y = 'yellow'
    G = 'dark bluish grey'
    R = spin(UP, 90)

    def add(p, c, x, y, z, rot=ID):
        return m.add(p, color=c, pose=move(x, y, z) @ rot)

    # The floor, forward spine, and four transverse suspension members.
    add('3035', G, 0, 0, 0, R)
    add('2445', G, 0, -8, -100, R)
    add('3020', G, 0, -8, 100, R)
    for z, c in [(110, G), (130, 'dark red'), (-150, G), (-130, G)]:
        add('3666', c, 0, 0, z)

    for x in [-50, 50]:
        rot = spin(UP, 90 if x > 0 else -90)
        for z in [-140, 120]:
            mount = add('2458', 'light bluish grey', x, -24, z, rot)
            # The original wheel's center sits 30 LDU outside its mount.
            rim = add('55981', 'light bluish grey', x + (30 if x > 0 else -30), -14, z, spin(UP, -90 if x > 0 else 90))
            m.attach('30648', to=rim.fixed[0], by=('fixed', 0), orient=rim.pose, color='rubber black')

    nose = add('3034', Y, 0, -16, -100, R)
    add('3298', Y, 0, -40, -170)
    add('3666', Y, 0, -16, -210)
    for x in [-50, 50]:
        add('54200', Y, x, -16, -210)
    add('3020', Y, 0, -24, -100, R)
    add('3021', Y, 0, -32, -90, R)
    add('3023b', Y, 0, -24, -150)
    add('3023b', Y, 0, -32, -150)
    add('2412b', 'black', 0, -40, -150)
    add('3666', Y, 0, -32, -130)

    # Open cockpit and broad side pods.
    add('3068b', 'dark red', 0, -16, 0)
    for s in [-1, 1]:
        wall = add('30414', G, s * 30, -24, 0, spin(UP, s * 90))
        add('3666', Y, s * 30, -32, -20, R)
        # Curved fairing sits directly on the wall's side studs.
        curve_rot = spin((0, 0, 1), 90 if s > 0 else -90) @ spin(UP, 180)
        add('50950', G, s * 64, -14, 10, curve_rot)
        corner_rot = ID if s > 0 else spin(UP, 180)
        add('2420', Y, s * 30, -40, -10 if s > 0 else 10, corner_rot)
        add('2431', Y, s * 50, -48, 0, R)
        add('2412b', 'light bluish grey', s * 30, -48, 0, R)
        add('54200', Y, s * 30, -32, -50)
        # Dark vents hide the exposed forward side studs.
        target = wall.open.near((s * 40, -14, -30))
        m.attach('2412b', to=target, by=('hole', 1),
                 orient=R @ spin((1, 0, 0), s * 90), color='black')

    # Raised engine cowl and a low gray seat back.
    add('3022', 'black', 0, -8, 40)
    for x in [-10, 10]:
        add('3004', 'black', x, -32, 60, R)
    add('41770', Y, -20, -40, 80, spin(UP, 180))
    add('41769', Y, 20, -40, 80, spin(UP, 180))
    for x in [-10, 10]:
        add('50950', Y, x, -64, 70, spin(UP, 180))
        add('54200', G, x, -8, 30, spin(UP, 180))

    # Rear axle fairing and hinged rear wing.
    add('3795', Y, 0, -32, 120)
    bar = add('48336', 'black', 0, -40, 130, spin(UP, 180))
    wing_rot = spin((1, 0, 0), 44)
    clips = []
    for slide in [-10, 10]:
        clips.append(m.attach('6019', to=bar.bar[0], by=('clip', 0), orient=wing_rot, slide=slide, color=Y))
    # Both clips share the same local wing plane.
    wings = []
    for clip in clips:
        x = clip.stud[0].at[0]
        part = '43722' if x < 0 else '43723'
        rot = wing_rot @ spin(UP, -90 if x < 0 else 90)
        wings.append(m.attach(part, to=clip.stud[0], by=('hole', 3 if x < 0 else 2), orient=rot, color=Y))
    # A transverse tile joins both halves of the wing.
    left = wings[0]
    m.attach('2431', to=left.stud[2], by=('hole', 1), orient=wing_rot, color=Y)

    light_bar = add('48336', 'black', 0, -16, 130, spin(UP, 180))
    light = m.attach('6019', to=light_bar.bar[0], by=('clip', 0), orient=spin((1, 0, 0), -126) @ spin(UP, 180), color=Y)
    m.attach('6141', to=light.stud[0], by=('tube', 0), color='trans red')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
