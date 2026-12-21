"""A 29-piece Galactic Peace Keeper, retaining its canopy and Police panels."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Galactic Peace Keeper - compact')
    def add(part, color, xyz, rot=ID):
        return m.add(part, color=color, pose=move(*xyz) @ rot)
    quarter = spin(UP, 90)
    half = spin(UP, 180)
    # Central keel and broad, hollow supporting slopes.
    add('3034', 'blue', (0, 0, -22), quarter)
    add('4854', 'blue', (0, -24, -22), quarter)
    add('4854', 'blue', (0, -24, 78), quarter)
    add('4856', 'black', (0, -24, -132), half)
    for x in (-30, 30):
        add('3666', 'black', (x, -32, 18 if x < 0 else 78), quarter)
    add('3001', 'black', (0, -56, 18))
    add('3020', 'black', (0, -64, 18))
    top = add('3004', 'blue', (0, -88, 8))
    roof = m.attach('4315', to=top.stud.near((-10, -88, 8)), by=('hole', 1), orient=ID, color='blue')
    m.attach('2507', to=roof.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    # The long printed fairings hang from a single transverse beam.
    beam = add('3460', 'black', (0, -40, 88))
    for x, part, rot in [(-50, '2468p53', spin((1,0,0),90) @ half),
                         (50, '2468p54', spin((1,0,0),90) @ half @ spin(UP,-90))]:
        lamp = m.attach('4070', to=beam.stud.near((x,-40,88)), by=('hole',1), orient=ID, color='blue')
        m.attach(part, to=lamp.open[0], by=('hole',0), orient=rot, color='black')
    # Short fixed wings carry the characteristic red forward lamps.
    add('3460', 'black', (0,8,8))
    for x, rot in [(-90,quarter),(90,half)]:
        wing = add('2450', 'blue', (x,0,28),rot)
        gun = m.attach('4733', to=wing.stud.near((x*11/9,0,48)), by=('hole',0), orient=ID, color='black')
        m.attach('4589', to=gun.open[2], by=('tube',0), color='trans red')
    # A horizontal equipment pod preserves the long rear silhouette.
    mount = add('4625', 'blue', (0, -40, 128), half)
    m.attach('4857', to=mount.hinge[0], by=('hinge',0), orient=spin((1,0,0),90) @ half, color='blue')
    for x, stem, rot in [(-30,'2362ap53',spin((1,0,0),90) @ spin(UP,90)),
                         (30,'2362ap54',spin((1,0,0),90) @ spin(UP,-90))]:
        add(stem, 'black', (x,-80,110), rot)
    add('4854','blue',(0,-80,166),spin((1,0,0),90))
    # A broad rear foot shares the ground plane with the wing crossbeam.
    add('4859','black',(0,8,58))
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
