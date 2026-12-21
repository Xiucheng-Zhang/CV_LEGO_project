from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    """Return the connected 29-piece police spacecraft using original stock."""
    m = Assembly('Galactic Peace Keeper reduced')
    base = m.add('3034', pose=move(0, 0, -2) @ spin(UP, 90), color='blue')
    nose = m.attach('4856', to=base.stud.near((-10, 0, -72)), by=('hole', 3), orient=spin(UP, 180), color='black')
    # Cabin spine and forward glazing.
    brick = m.attach('4033', to=base.stud.near((-10,0,8)), by=('hole',1), orient=ID, color='blue')
    brick = m.attach('3023b', to=brick.open[1], by=('hole',0), orient=ID, color='black')
    hinge = m.attach('4315', to=brick.stud[0], by=('hole', 1), orient=ID, color='blue')
    m.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    m.attach('4859', to=nose.open.near((-10, -24, -172)), by=('hole', 1), orient=ID, color='black')
    # One crossbeam supports both fairings and winglets.
    beam = m.attach('3460', to=base.stud.near((-10, 0, 68)), by=('hole', 3), orient=ID, color='black')
    for side, stem in [(-1, '2468p53'), (1, '2468p54')]:
        holder = m.attach('4070', to=beam.stud.near((side*50, -8, 68)), by=('hole', 1), orient=ID, color='blue')
        # Both long fairings point forward, with the marked faces outward.
        rotation = Pose(rot=(-1,0,0, 0,0,1, 0,1,0)) if side < 0 else Pose(rot=(0,0,-1, -1,0,0, 0,1,0))
        m.attach(stem, to=holder.open[0], by=('hole',0), orient=rotation, color='black')
        wingrot = spin(UP,90) if side < 0 else spin(UP,180)
        wing = m.attach('2450', to=beam.hole.near((side*70,0,68)), by=('stud',0 if side<0 else 5), orient=wingrot, color='blue')
        pod = m.attach('4733', to=wing.stud.near((side*110,0,108)), by=('hole',0), orient=ID, color='black')
        m.attach('4589', to=pod.open[2], by=('tube',0), color='trans red')
    # A sideways compartment: its local vertical becomes the ship's length.
    tail = Assembly('Rear compartment')
    end = tail.add('4854', color='blue')
    panels = []
    spacer = tail.attach('3001', to=end.stud[0], by=('hole',0), orient=ID, color='black')
    for side, stem in [(-1, '2362ap54'), (1, '2362ap53')]:
        panels.append(tail.attach(stem, to=spacer.stud.near((side*30,-8,side*10)), by=('hole',0), orient=spin(UP,-side*90), color='black'))
    tail.attach('3020', to=panels[1].stud.near((30,-80,10)), by=('hole',7), orient=ID, color='black')
    for side in (-1,1):
        tail.attach('3957a', to=end.open.near((side*30,0,-30)), by=('tube',0), orient=ID, color='trans red')
    mount = m.attach('4070', to=base.stud.near((10,0,28)), by=('hole',1), orient=spin(UP,180), color='blue')
    mount = m.attach('4070', to=mount.stud[0], by=('hole',1), orient=spin(UP,180), color='blue')
    mount_plate = m.attach('3023b', to=mount.open[0], by=('hole',0), orient=spin((1,0,0),-90) @ spin(UP,-90), color='blue')
    m.attach(tail, to=mount_plate.stud[1], by=end.hole[5], orient=spin((1,0,0),-90))
    m.attach('3039p23', to=base.stud.near((-10,0,-52)), by=('hole',0), orient=ID, color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
