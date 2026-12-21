"""A compact, 27-piece Thanos with a hollow lavender head."""
from brickagent import Assembly, move, spin


def build():
    model = Assembly('Thanos, reduced')
    front = spin((1, 0, 0), 90)
    vertical_front = front @ spin((0, 1, 0), 90)
    right = spin((0, 1, 0), -90) @ vertical_front
    left = spin((0, 1, 0), 90) @ vertical_front
    back = spin((1, 0, 0), -90)

    def put(part, color, x, y, z, orient=None):
        pose = move(x, y, z)
        if orient is not None:
            pose = pose @ orient
        return model.add(part, color=color, pose=pose)

    # Broad display base, compact feet, and the printed blue tunic.
    put('3958', 'black', 0, -8, 0)
    put('3020', 'black', 0, -16, 0)
    put('3010', 'dark blue', 0, -40, -10)
    put('3010', 'dark blue', 0, -64, 10)
    put('3010py0', 'dark blue', 0, -64, -10)

    # Two concealed bricks carry the head; its walls hang below the supports.
    for y in (-88, -112):
        put('3003', 'green', 0, y, 0)
    put('22885', 'light bluish grey', 0, -152, -10)
    put('22885', 'light bluish grey', 0, -152, 10, spin((0, 1, 0), 180))
    put('22885', 'light bluish grey', -30, -152, 0, spin((0, 1, 0), 90))
    put('22885', 'light bluish grey', 30, -152, 0, spin((0, 1, 0), -90))
    put('3020', 'medium lavender', 0, -160, 0)

    # The eyes and chin keep the original face, with a shallower head.
    for x in (-20, 20):
        put('3020', 'medium lavender', x, -112, -28, vertical_front)
    put('87079', 'medium lavender', 0, -132, -36, front)
    put('92593', 'medium lavender', 0, -102, -36, front)
    put('2431pzi', 'medium lavender', 0, -82, -36, front)
    for x in (-30, 30):
        put('98138pz0', 'black', x, -102, -44, front)
    put('3020', 'medium lavender', 0, -112, 28, back)
    for y in (-132, -92):
        put('87079', 'medium lavender', 0, y, 36, back)
    put('3020', 'medium lavender', -48, -112, 0, left)
    put('3020', 'medium lavender', 48, -112, 0, right)

    # A lavender hand and the gold Infinity Gauntlet, including its stone print.
    put('85984', 'medium lavender', -48, -72, -10, left)
    put('3022', 'pearl gold', 56, -72, 0, right)
    put('3069bpzj', 'pearl gold', 64, -72, -10, right)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
