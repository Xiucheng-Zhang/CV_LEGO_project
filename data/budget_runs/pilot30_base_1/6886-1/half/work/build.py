"""57-piece Galactic Peace Keeper, using only the original set inventory."""
from brickagent import Assembly, Pose, spin, check, connections, parts

def build():
    model = Assembly('Galactic Peace Keeper')
    def add(part, color, xyz, rot=(1,0,0,0,1,0,0,0,1)):
        return model.add(part, color=color, pose=Pose(tuple(rot), tuple(xyz)))
    # Shallow chassis, pointed nose, and original red canopy.
    add('3034', 1, (0, 0, -22), (0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0))
    add('4856', 0, (0.0, -24.0, -132.0), (-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0))
    add('3039p23', 1, (0.0, -32.0, -92.0), (-1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, -1.0))
    add('2450', 0, (50.0, -32.0, -132.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    add('2450', 0, (-50.0, -32.0, -132.0), (0.0, 0.0, 1.0, 0.0, 1.0, 0.0, -1.0, 0.0, 0.0))
    add('4859', 0, (0.0, -32.0, -202.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    add('4315', 1, (0.0, -88.0, 8.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    add('2507', 36, (0.0, -84.0, -6.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    add('3001', 0, (0,-24,18))
    add('3747a', 1, (0,-48,28))
    add('3004', 1, (0,-72,8))
    add('3710', 1, (0,-80,8))
    # Long lower rails support the rear of the spacecraft.
    add('3666', 0, (-10,-8,98), (0,0,1,0,1,0,-1,0,0))
    add('3666', 0, (10,-8,98), (0,0,1,0,1,0,-1,0,0))
    add('3460', 0, (0,-16,108))
    add('4070', 1, (-50.0, -40.0, 108.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    left_fairing = add('2468p53', 0, (-50.0, -30.0, -34.0), (-1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.0, 0.0))
    add('4070', 1, (50.0, -40.0, 108.0), (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    right_fairing = add('2468p54', 0, (50.0, -30.0, -34.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    model.attach('6141', to=left_fairing.open[0], by=('tube',0), color='trans red', orient=Pose((-1,0,0,0,0,1,0,1,0)))
    model.attach('6141', to=right_fairing.open[0], by=('tube',0), color='trans red', orient=Pose((-1,0,0,0,0,1,0,1,0)))
    # Rear police pod: retain its printed walls, four red bars, and exhausts.
    add('4854', 1, (0.0, -82.0, 178.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('4590', 0, (-30.0, -82.0, 202.0), (0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('4590', 0, (30.0, -82.0, 202.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('3004', 1, (-30.0, -82.0, 170.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('3004', 1, (30.0, -82.0, 170.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('4623', 0, (0.0, -52.0, 170.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('4033', 1, (0.0, -52.0, 98.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('2362ap53', 0, (-30.0, -82.0, 98.0), (0.0, 0.0, -1.0, -1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    add('2362ap54', 0, (30.0, -82.0, 98.0), (0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0))
    pod_bar = add('4623', 0, (0.0, -52.0, 90.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('3957a', 36, (30.0, -112.0, 170.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('3957a', 36, (10.0, -112.0, 170.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('3957a', 36, (-10.0, -112.0, 170.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    add('3957a', 36, (-30.0, -112.0, 170.0), (1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 1.0, 0.0))
    hinge = add('4625',1,(0,-52,82),(-1,0,0,0,0,1,0,1,0))
    cap = model.attach('4857',to=hinge.hinge[0],by=('hinge',0),color='blue',orient=spin((1,0,0),10) @ Pose((-1,0,0,0,0,1,0,1,0)))
    model.attach('3068b',to=cap.stud[2],by=('hole',0),color='black',orient=spin((1,0,0),10) @ Pose((-1,0,0,0,0,1,0,1,0)))
    add('3068b',0,(0,-82,186),(1,0,0,0,0,-1,0,1,0))
    add('2412a',1,(0,-32,-172))
    # The pod's lower bar inserts into a reversed headlight brick.
    # A jumper seats that brick on the two chassis rails.
    model.attach('4070',to=pod_bar.bar[0],by=('clip',0),orient=Pose((-1,0,0,0,1,0,0,0,-1)),slide=10,color='blue')
    add('3794a',0,(0,-16,68))
    # Simplified outboard wings and red forward lights.
    add('3460', 0, (0,-8,-12))
    for side in [-1,1]:
        rot = (0,0,-1,0,1,0,1,0,0) if side < 0 else (-1,0,0,0,1,0,0,0,-1)
        add('3710',0,(side*80,-16,-12))
        add('2450',1,(side*130,-24,8),rot)
        gun=add('4733',0,(side*130,-48,-12))
        model.attach('4589',to=gun.open[2],by=('tube',0),color='trans red',orient=Pose((1,0,0,0,0,-1,0,1,0)))
        add('6141',36,(side*150,-32,28))
        grip_rot = Pose((0,-side,0,-side,0,0,0,0,-1))
        grip = model.attach('4592',to=gun.open[1 if side<0 else 4],by=('tube',0),orient=grip_rot,color='black')
        model.attach('4593',to=grip.hinge[0],by=('hinge',0),orient=Pose((0,0,-side,-side,0,0,0,1,0)),color='black')
    return model

if __name__ == '__main__':
    m=build()
    assert len(parts(m)) <= 57
    assert len(connections(m).components) == 1
    check(m)
    m.write('model.mpd')
