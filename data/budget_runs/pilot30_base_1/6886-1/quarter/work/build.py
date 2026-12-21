from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    """Build the 29-piece redesign using only the original inventory."""
    m = Assembly('Galactic Peace Keeper — compact')
    def put(part, c, xyz, r=ID):
        return m.add(part, color=c, pose=move(*xyz) @ r)
    turn = spin(UP, 90)
    back = spin(UP, 180)
    put('3034', 'blue', (0, 0, -2), turn)
    put('3747a', 'blue', (0, -24, -72))
    put('4856', 'black', (0, -48, -132), back)
    put('4859', 'black', (0, -56, -202))
    put('4854', 'blue', (0, -24, -22), turn)
    put('4854', 'blue', (0, -24, 78), turn)
    put('3460', 'black', (0, -32, 88))
    for x in [-70, 70]:
        put('4070', 'blue', (x, -64, 88))
    # Large original printed fairings; their rear holes seat on headlights.
    left_rot = Pose(rot=(-1,0,0, 0,0,1, 0,1,0))
    right_rot = Pose(rot=(0,0,-1, -1,0,0, 0,1,0))
    put('2468p53', 'black', (-70, -54, -54), left_rot)
    put('2468p54', 'black', (70, -54, -54), right_rot)
    # Cockpit bridge, raised above the long red canopy.
    put('3020', 'black', (0, -32, -2))
    put('3001', 'black', (0, -56, -2))
    for x in [-20,20]:
        put('3004', 'blue', (x, -80, 8))
    for x in [-30, 30]:
        put('3666', 'black', (x, -88, 58), turn)
    put('3004', 'blue', (-20, -112, 8))
    holder = put('4315', 'blue', (0, -120, 8))
    m.attach('2507', to=holder.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    for x in [-90,90]:
        put('2450', 'blue', (x, -40, 108), turn if x < 0 else back)
    # The aft pod uses the printed panels as structural walls.
    pod_rot = Pose(rot=(1,0,0, 0,0,-1, 0,1,0))
    for x, stem, rot in [(-30, '2362ap53', right_rot), (30, '2362ap54', Pose(rot=(0,0,1, 1,0,0, 0,1,0)))]:
        put('4070', 'blue', (x, -112, 68))
        put(stem, 'black', (x, -112, 78), rot)
    bulkhead = put('4857', 'blue', (0, -112, 150), pod_rot)
    for i in [3, 5]:
        m.attach('3957a', to=bulkhead.stud[i], by=('tube',0), orient=pod_rot, color='trans red')
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
