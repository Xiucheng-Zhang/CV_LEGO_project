"""A compact six-wheel logging truck, retaining its stake bed and grapple crane."""
from brickagent import Assembly, ID, UP, Pose, move, spin, connectors


def build():
    m = Assembly('compact logging truck')
    placed = []

    def put(stem, color, x, y, z, orient=ID):
        """Seat a planned grid position through an existing stud where possible."""
        pose = move(x, y, z) @ orient
        for c in connectors(stem, 'hole'):
            target = pose(c.at)
            axis = pose.dir(c.axis)
            for old in placed:
                for typ in ('stud', 'open'):
                    for stud in getattr(old, typ):
                        if sum((a-b)**2 for a,b in zip(target, stud.at)) < 1e-8 and sum((a-b)**2 for a,b in zip(axis, stud.axis)) < 1e-8:
                            p = m.attach(stem, to=stud, by=c, orient=orient, color=color)
                            placed.append(p)
                            return p
        p = m.add(stem, pose=pose, color=color)
        placed.append(p)
        return p

    # Two full-length rails join all six axle mounts directly.
    for x in (-10, 10):
        put('2465', 'black', x, -28, -20, spin(UP, 90))
    for z in (-120, 40, 120):
        for side in (-1, 1):
            mount = put('4488', 'black', 20*side, -4, z, spin(UP, 0 if side == 1 else 180))
            wheel = m.attach('6014a', to=mount.hinge[0], by=('hinge', 0), color='light bluish grey')
            m.attach('87697', to=wheel.fixed[0], by=('fixed', 0), color='rubber black')
            put('50745', 'black', 40*side, -28, z, spin(UP, 90 if side == 1 else -90))

    # Broad cab floor, a yellow waistline, four tall wall panels and doors.
    put('3666', 'green', 0, -36, -130)
    put('3795', 'light bluish grey', 0, -36, -100)
    nose = put('87609', 'green', 0, -44, -170)
    for side in (-1, 1):
        put('3710', 'yellow', 50*side, -44, -140, spin(UP, 90))
    put('3666', 'yellow', 0, -44, -90)
    for x in (-20, 20):
        put('87544', 'green', x, -116, -90)
    for side in (-1, 1):
        put('87544', 'green', 50*side, -116, -100, spin(UP, 90 if side == 1 else -90))
        put('3822' if side == 1 else '3821', 'green', 50*side, -68, -170)
    put('4176', 'trans clear', 0, -116, -170)
    put('3666', 'black', 0, -124, -170)
    put('3666', 'green', 0, -124, -90)
    for side in (-1, 1):
        clip = put('4085c', 'black', 50*side, -124, -110, spin(UP, 90 if side == 1 else -90))
        m.attach('58176', to=clip.clip[0], by=('bar', 0), orient=ID, slide=8, color='trans orange')
    put('52031', 'green', 0, -140, -110)
    put('3829c01', 'blue', 20, -44, -130)
    # A vertical green fascia, two lamps, two grille panels and a wide bumper.
    fascia = put('87609', 'green', 0, -58, -196, Pose((-1,0,0, 0,0,1, 0,1,0)))
    face = Pose((-1,0,0, 0,0,1, 0,1,0))
    for i in (0, 2):
        m.attach('2412b', to=fascia.stud[i], by=('hole', 0), orient=face, color='black')
    for i in (4, 10):
        m.attach('54200', to=fascia.stud[i], by=('hole', 0), orient=face, color='trans clear')
    m.attach('6636', to=fascia.stud[5], by=('hole', 0), orient=face, color='black')

    # Low green cross-members leave the middle of the loading bed open.
    deck = put('3832', 'light bluish grey', 0, -36, 60, spin(UP, 90))
    put('3032', 'green', 0, -44, 0, spin(UP, 90))
    for z in (0, 80):
        stakes = []
        for side in (-1, 1):
            if z == 80:
                put('3021', 'green', 30*side, -44, z)
            clip = put('92280', 'light bluish grey', 30*side, -52, z, spin(UP, 90))
            stakes.append(m.attach('87617', to=clip.clip[0], by=('bar', 0), slide=0.5*side, orient=spin(UP, -90 if side == 1 else 90), color='black'))
        m.attach('92338-f2', to=stakes[0].open[0], by=('tube',0), orient=spin(UP,-90), color='dark bluish grey')
    put('3795', 'light bluish grey', 0, -44, 140)

    # Crane column, platform and blue operator's seat.
    base = put('3941', 'yellow', -20, -68, 140)
    band = m.attach('4032b', to=base.stud[0], by=('hole', 0), orient=ID, color='light bluish grey')
    upper = m.attach('3941', to=band.stud[0], by=('hole', 0), orient=ID, color='yellow')
    platform = m.attach('11212', to=upper.stud[0], by=('hole', 4), orient=ID, color='dark bluish grey')
    # Parts on this platform follow the original offset layout, without its swivel.
    px, py, pz = platform.pose.t
    seat = put('4079', 'blue', px-10, py-8, pz+10)
    pivot = put('2458', 'dark bluish grey', px+20, py-24, pz-10, spin(UP, 90))
    block = m.attach('63869', to=pivot.pin[0], by=('socket', 0), slide=4, orient=Pose((0,0,-1, 1,0,0, 0,-1,0)), color='light bluish grey')
    axle = m.attach('32062', to=block.cross[0], by=('axle', 0), slide=10, color='red')
    root = m.attach('30552', to=axle.axle[0], by=('cross', 0), slide=10, orient=Pose((-1,0,0, 0,0,1, 0,1,0)), color='black')
    # Rise diagonally towards the cab, then reach horizontally over the bed.
    arm_orientation = Pose((0,0,1, -0.7071067811865476,0.7071067811865476,0, -0.7071067811865476,-0.7071067811865476,0))
    arm = m.attach('30387', to=root.hinge[0], by=('hinge', 1), orient=arm_orientation, color='yellow')
    tip = m.attach('30387', to=arm.hinge[0], by=('hinge', 1), orient=spin(UP,-90), color='yellow')
    end = m.attach('30396', to=tip.hinge[0], by=('hinge', 0), orient=Pose((-1,0,0, 0,0,1, 0,1,0)), color='yellow')
    pin = m.attach('6628', to=end.ball[0], by=('ball', 0), orient=spin((0,0,1),90), color='black')
    head = m.attach('3700', to=pin.pin[0], by=('socket', 0), orient=Pose((0,1,0, 0,0,-1, -1,0,0)), color='yellow')
    # A compact grey cheek lowers the jaw axle clear of the bed chains.
    head_orientation = Pose((0,1,0, 0,0,-1, -1,0,0))
    cheek = m.attach('3022', to=head.open[0], by=('hole',1), orient=head_orientation, color='light bluish grey')
    holder = m.attach('4085c', to=cheek.stud[0], by=('hole',0), orient=head_orientation, color='black')
    bar = m.attach('30374', to=holder.clip[0], by=('bar',0), slide=-8, orient=spin((0,0,1),90), color='yellow')
    for shift, flip in ((-28,False),(8,True),(28,False)):
        m.attach('92220', to=bar.bar[0], by=('clip',0), slide=shift, orient=spin(UP,180 if flip else 0) @ spin((1,0,0),30), color='yellow')
    m.attach('4150', to=holder.stud[0], by=('hole',0), orient=head_orientation, color='yellow')
    m.attach('4032b', to=head.hole[2], by=('stud',1), orient=head_orientation, color='yellow')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
