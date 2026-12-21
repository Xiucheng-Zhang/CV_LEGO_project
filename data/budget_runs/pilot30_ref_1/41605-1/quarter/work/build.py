"""A 27-piece, hollow-headed Thanos BrickHeadz reduction."""
from brickagent import Assembly, Pose, check, connections, parts


def build():
    model = Assembly('Thanos — compact')
    def put(part, color, xyz, rot=None):
        return model.add(part, color=color, pose=Pose(t=xyz, **({'rot': rot} if rot else {})))

    # A broad display stand, two gold boots and a single neck support plate.
    put('3958', 'black', (0, 0, 0))
    for x in (-20, 20):
        put('3022', 'pearl gold', (x, -8, -20))
    put('3020', 'black', (0, -64, -20))
    put('3010', 'dark blue', (0, -32, -30))
    put('3010', 'dark blue', (0, -56, 10))
    put('3010py0', 'dark blue', (0, -56, -30))

    left_turn = (0,0,1, 0,1,0, -1,0,0)
    right_turn = (0,0,-1, 0,1,0, 1,0,0)
    left_face = (0,1,0, 1,0,0, 0,0,-1)
    right_face = (0,-1,0, 1,0,0, 0,0,1)
    # Side-stud shoulder bricks carry the simplified hands.
    left = put('11211', 'red', (-30, -32, 0), left_turn)
    right = put('11211', 'red', (30, -32, 0), right_turn)
    model.attach('3068b', to=left.open[0], by=('hole', 2),
                 orient=Pose(rot=left_face), color='medium lavender')
    model.attach('3022', to=right.open[0], by=('hole', 2),
                        orient=Pose(rot=right_face), color='pearl gold')

    # Four pillars support the front, back and roof of the hollow head.
    back_turn = (-1,0,0, 0,1,0, 0,0,-1)
    for y in (-104, -144):
        put('22885', 'light bluish grey', (0, y, -30))
        put('22885', 'light bluish grey', (0, y, -10), back_turn)
    for x, rot in ((-30, left_turn), (30, right_turn)):
        put('22885', 'light bluish grey', (x, -104, -20), rot)

    front = (1,0,0, 0,0,-1, 0,1,0)
    put('87079', 'medium lavender', (0, -124, -48), front)
    eyes = put('92593', 'medium lavender', (0, -94, -48), front)
    put('2431pzi', 'medium lavender', (0, -74, -48), front)
    back = (1,0,0, 0,0,1, 0,-1,0)
    for y in (-124, -84):
        put('87079', 'medium lavender', (0, y, 8), back)
    put('87079', 'medium lavender', (-48, -104, -20), left_face)
    put('87079', 'medium lavender', (48, -104, -20), right_face)
    put('3020', 'medium lavender', (0, -152, -20))
    for stud in eyes.stud:
        model.attach('98138pz0', to=stud, by=('tube', 0),
                     orient=Pose(rot=front), color='black')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    assert len(parts(model)) <= 27
    assert len(connections(model).components) == 1
    model.write('model.mpd')
