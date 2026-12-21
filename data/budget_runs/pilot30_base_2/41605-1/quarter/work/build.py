"""A compact, 27-piece Thanos with his printed face and Infinity Gauntlet."""
from brickagent import Assembly, ID, move, spin, UP


def build():
    model = Assembly('Thanos — compact')
    def put(part, color, x, y, z, orientation=ID):
        return model.add(part, color=color, pose=move(x, y - 8, z) @ orientation)

    front = spin((1, 0, 0), 90)
    back = spin((1, 0, 0), -90)
    left = spin((0, 0, 1), -90) @ spin(UP, 180)
    right = spin((0, 0, 1), 90)

    model.add('3958', color='black')
    for x in (-30, 30):
        put('3024', 'pearl gold', x, 0, -10)
    put('3020', 'black', 0, -8, 0)
    for z in (-10, 10):
        put('3010', 'dark blue', 0, -32, z)
    put('3010py0', 'dark blue', 0, -56, -10)
    for y in (-40, -48):
        put('3710', 'dark blue', 0, y, 10)

    # A hollow, shallow head: its top plate ties the four walls together.
    for y in (-96, -136):
        put('22885', 'light bluish grey', 0, y, -10)
    put('22885', 'light bluish grey', 0, -136, 10, spin(UP, 180))
    for x, angle in ((-30, -90), (30, 90)):
        put('22885', 'light bluish grey', x, -136, 0, spin(UP, angle))
    put('3020', 'medium lavender', 0, -144, 0)
    put('87079', 'medium lavender', 0, -116, -28, front)
    eye_bar = put('92593', 'medium lavender', 0, -86, -28, front)
    put('2431pzi', 'medium lavender', 0, -66, -28, front)
    for stud in eye_bar.stud:
        model.attach('98138pz0', color='black', to=stud, by=('tube', 0), orient=front)
    for x in (-20, 20):
        put('87079', 'medium lavender', x, -96, 28,
            back @ spin((0, 1, 0), 90))
    left_side = put('3020', 'medium lavender', -48, -96, 0, left)
    right_side = put('3020', 'medium lavender', 48, -96, 0, right)

    # The lowest side studs carry the purple fist and gold gauntlet.
    model.attach('3068b', color='medium lavender', to=left_side.stud[6],
                 by=('hole', 0), orient=left)
    gauntlet = model.attach('3022', color='pearl gold', to=right_side.stud[6],
                            by=('hole', 0), orient=right)
    model.attach('3069bpzj', color='pearl gold', to=gauntlet.stud[0],
                 by=('hole', 0), orient=right)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
