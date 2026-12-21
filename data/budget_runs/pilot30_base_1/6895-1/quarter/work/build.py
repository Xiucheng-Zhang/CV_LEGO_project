"""A compact Space Police rover using the original inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Spy-Trak compact')
    def put(stem, xyz, color='black', rotation=ID):
        return model.add(stem, pose=move(*xyz) @ rotation, color=color)
    turn = spin(UP, 90)
    # A longitudinal spine locks the two wheel crossmembers together.
    put('3034', (0, -24, 0), rotation=turn)
    put('3032', (0, -16, -80))
    put('3795', (0, -16, 80))
    nose = put('4732', (0, -24, -160))
    put('3022', (0, -16, -240))
    for z, color in [(-80, 'black'), (80, 'blue')]:
        for side in [-1, 1]:
            mount = put('2444', (side * 60, -8, z), color,
                        ID if side == 1 else spin(UP, 180))
            pin = model.attach('3673', to=mount.socket[0], by=('pin', 0),
                               orient=ID if side == 1 else spin(UP,180), color='light grey')
            model.attach('2515a', to=pin.pin[1], by=('socket', 0),
                         orient=spin(UP, 90 if side == 1 else -90), color='black')
    # The original one-piece canopy retains the long, low nose.
    put('3001', (0, -48, -40), 'blue')
    put('3037', (0, -72, -50), 'blue', spin(UP, 180))
    hinge = put('4315', (0, -80, -50))
    model.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    # The pod lies lengthwise, keeping its printed panels horizontal.
    put('3039', (0,-48,50))
    support = put('3700', (0,-72,50))
    window_rotation = spin((1,0,0), 90)
    adapter = model.attach('3794a', to=support.hole[1], by=('open',0),
                           orient=window_rotation, color='black')
    window = model.attach('4033', to=adapter.hole[0], by=('open',1),
                          orient=window_rotation, color='blue')
    model.attach('3855b', to=window.hinge[0], by=('hinge',0),
                 orient=window_rotation, color='trans red')
    end_rotation = Pose((-1,0,0, 0,0,1, 0,1,0))
    rear = put('4854', (0,-92,140), 'blue', end_rotation)
    put('2362ap53', (-30,-92,84), rotation=Pose((0,0,-1, -1,0,0, 0,1,0)))
    put('2362ap54', (30,-92,84), rotation=Pose((0,0,1, 1,0,0, 0,1,0)))
    put('3020', (0,-92,76), 'blue', end_rotation)
    for i in [0,2,4,6]:
        model.attach('3957a', to=rear.open[i], by=('tube',0),
                     orient=end_rotation, color='trans red')
    model.attach('73587p01', to=nose.stud[11], by=('tube',0),
                 orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
