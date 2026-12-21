"""An 87-piece Big Ben using the original set's inventory.

Thin vertical panels replace the original tower's numerous small columns.
The printed clocks, spire, lawn, nameplate and turreted lower wing are retained.
"""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Big Ben')
    vertical = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)

    def add(part, x, y, z, color='tan', orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    def above(part, support, source=('hole', 0), color='tan', orient=ID):
        return model.attach(part, to=support, by=source,
                            orient=orient, color=color)

    def facade(core, part, angle, source):
        orient = spin(UP, angle) @ vertical
        axis = (orient.rot[1], orient.rot[4], orient.rot[7])
        target = min((core.open[i] for i in range(1, 5)),
                     key=lambda c: sum((c.axis[j] - axis[j]) ** 2
                                       for j in range(3)))
        return model.attach(part, to=target, by=source,
                            orient=orient, color='tan')

    # Original display footprint. Both long front tiles bridge the base seam.
    for x in (-60, 60):
        add('3033', x, -8, 0, 'black', spin(UP, 90))
    add('4162p0g', 0, -16, -90, 'black')
    add('4162', 0, -16, -70, 'light bluish grey')
    for x in (-90, 90):
        add('4162', x, -16, 0, 'light bluish grey', spin(UP, 90))
    for x in (-60, -20):
        add('3021', x, -16, -30, 'dark green', spin(UP, 90))

    # Offset panels meet at their edges around a central load-bearing spine.
    spine = add('3005', 50, -32, -30)
    for level in range(4):
        core = above('4733', spine.stud[0], color='black')
        for side in range(4):
            wide = level < 3 or side % 2 == 0
            facade(core, '3021' if wide else '3623', side * 90,
                   ('hole', 2 if wide else 1))
        if level < 3:
            spine = above('3005', core.open[0])
            spine = above('6141', spine.stud[0], ('tube', 0))
            spine = above('6141', spine.stud[0], ('tube', 0))

    # Four upright original clock faces surrounding a compact clock chamber.
    neck = above('3005', core.open[0])
    clock_floor = above('3022', neck.stud[0], ('tube', 0))
    for dx, dz, angle in ((-10, -10, 0), (10, -10, 90),
                          (10, 10, 180), (-10, 10, 270)):
        stud = clock_floor.stud.near((50 + dx, -280, -30 + dz))
        holder = above('87087', stud, color='white', orient=spin(UP, angle))
        above('4150p03', holder.open[0], ('hole', 1), 'white',
              spin(UP, angle) @ spin((1, 0, 0), 90))
    add('3022', 50, -312, -30)
    for dx in (-10, 10):
        for dz in (-10, 10):
            add('3062b', 50 + dx, -336, -30 + dz)
    roof_base = add('3022', 50, -344, -30)
    roof = above('3688', roof_base.stud[0], color='dark bluish grey')
    above('59900', roof.open[0], ('tube', 0), 'dark bluish grey')

    # Two bays of the lower wing, with a closed upper storey and four pinnacles.
    for x in (-30, 10):
        foot = add('3005', x, -32, 50)
        lower = above('4733', foot.stud[0], color='black')
        for angle in (0, 180):
            panel = facade(lower, '3004', angle, ('hole', 0))
            if x == -30 and angle == 0:
                above('3623', panel.stud[0], orient=spin((1, 0, 0), 90))
        middle = above('6141', lower.open[0], ('tube', 0))
        middle = above('6141', middle.stud[0], ('tube', 0))
        upper = above('4733', middle.stud[0], color='black')
        for angle in (0, 180):
            facade(upper, '3021', angle, ('hole', 2 if angle == 0 else 3))
        facade(upper, '3622', 270 if x == -30 else 90, ('hole', 1))
        top = above('3005', upper.open[0])
        ledge = above('3623', top.stud[0], ('hole', 1), orient=spin(UP, 90))
        above('3044b', ledge.stud[1], color='dark bluish grey',
              orient=spin(UP, 90))
        for end in (0, 2):
            above('59900', ledge.stud[end], ('tube', 0))

    return model


if __name__ == '__main__':
    from brickagent import check, connections, parts, view

    model = build()
    assert len(parts(model)) <= 87
    assert len(connections(model).components) == 1
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
