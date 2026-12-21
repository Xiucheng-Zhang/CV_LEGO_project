"""A reduced-parts yellow Formula 1 racer, with the original wheelbase."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    m = Assembly('Formula 1 — lightweight')
    along = spin(UP, 90)
    reverse = spin(UP, 180)

    def put(part, color, x, y, z, rotation=ID):
        return m.add(part, color=color, pose=move(x, y, z) @ rotation)

    # The long central plates tie the four transverse axle supports together.
    put('3035', 72, 0, 0, 0, along)
    put('2445', 72, 0, -8, -100, along)
    put('3020', 72, 0, -8, 100, along)
    for z, c in [(-150, 72), (-130, 72), (110, 72), (130, 320)]:
        put('3666', c, 0, 0, z)
    for x in [-50, 50]:
        for z in [-140, 120]:
            rotation = spin(UP, 90 if x > 0 else -90)
            mount = put('2458', 71, x, -24, z, rotation)
            rim = put('55981', 71, 80 if x > 0 else -80, -14, z,
                      spin(UP, -90 if x > 0 else 90))
            m.attach('30648', to=rim.fixed[0], by=('fixed', 0), color=256)

    # Front wing and a broad yellow plate replace the small nose understructure.
    put('3034', 14, 0, -16, -120, along)
    put('3666', 14, 0, -16, -210)
    for x in [-50, 50]:
        put('3023b', 14, x, -8, -200, along)
        put('54200', 14, x, -8, -190)
    put('3298', 14, 0, -40, -170)
    for x in [-10, 10]:
        holders = []
        for z in [-130, -70]:
            holders.append(put('4070', 14, x, -40, z, spin(UP, 90 if x > 0 else -90)))
        r = Pose(rot=(0, -1, 0, 0, 0, -1, 1, 0, 0)) if x > 0 else Pose(rot=(0, 1, 0, 0, 0, 1, 1, 0, 0))
        m.attach('2431', to=holders[0].open[0], by=('hole', 0), orient=r, color=14)
    put('3020', 14, 0, -48, -120, along)
    put('3021', 14, 0, -48, -50, along)
    put('3666', 14, 0, -32, -150)
    put('2412b', 0, 0, -56, -150)
    for x in [-10, 10]:
        put('54200', 14, x, -48, -30)

    # Open cockpit, grey sidepods, and thin yellow cockpit rails.
    put('3068b', 320, 0, -16, 0)
    for x in [-30, 30]:
        put('30414', 72, x, -24, 20, spin(UP, 90 if x > 0 else -90))
        put('3004', 0, x, -24, -40, along)
        put('3666', 14, x, -32, 0, along)
        put('2412b', 71, x, -40, 0, along)
        r = Pose(rot=(0, -1, 0, -1, 0, 0, 0, 0, -1)) if x > 0 else Pose(rot=(0, 1, 0, 1, 0, 0, 0, 0, -1))
        put('50950', 72, 64 if x > 0 else -64, -14, 30, r)
    put('3023b', 320, 0, -8, 30)
    put('3794a', 320, 0, -16, 30)
    put('54200', 72, 0, -16, 30, reverse)

    # Tapered engine cover and exposed rear axle.
    put('3021', 14, 0, -16, 90, along)
    put('41770', 14, -20, -24, 100, reverse)
    put('41769', 14, 20, -24, 100, reverse)
    for x in [-10, 10]:
        put('50950', 14, x, -48, 70, reverse)
    put('3795', 14, 0, -32, 120)
    put('3022', 0, 0, -16, 140)
    put('3023b', 72, 0, -24, 150)
    handle = put('48336', 0, 0, -32, 150, reverse)

    # A clipped, inclined rear wing retains the original characteristic outline.
    tilt = spin((1, 0, 0), 44.027)
    clips = []
    for offset in [-10, 10]:
        clips.append(m.attach('6019', to=handle.bar[0], by=('clip', 0),
                              orient=tilt, slide=offset, color=14))
    left, right = sorted(clips, key=lambda p: p.stud[0].at[0])
    wing_left = m.attach('43722', to=left.stud[0], by=('hole', 3),
             orient=tilt @ spin(UP, -90), color=14)
    m.attach('43723', to=right.stud[0], by=('hole', 2),
             orient=tilt @ spin(UP, 90), color=14)
    m.attach('2431', to=wing_left.stud[2], by=('hole', 1), orient=tilt, color=14)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
