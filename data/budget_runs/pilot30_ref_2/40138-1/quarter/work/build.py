"""A compact Christmas train, built from the original set's inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Christmas train')
    turn = spin(UP, 90)

    def put(part, color, x, y, z, orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)

    # White floors sit in the recessed centres of the red wheel arches.
    for z, part in [(0, '3795'), (140, '3795'), (300, '3034')]:
        floor = put(part, 'white', 0, 0, z, turn)
        if z == 0:
            engine_floor = floor
    for z in [-40, 40, 140, 260, 340]:
        put('60212', 'red', 0, 0, z)
        axle = put('4600', 'black', 0, 16, z)
        for side in range(2):
            model.attach('93595', to=axle.bar[side], by=('clip', 0),
                         orient=spin(UP, -90 if side == 0 else 90),
                         slide=2 if side == 0 else -2, color='black')

    # Two low, rigid drawbars join the three cars into one object.
    put('3020', 'red', 0, -8, 80, turn)
    put('3031', 'red', 0, -8, 220)

    put('3020', 'red', 0, -8, -40)
    for x in [-30, 30]:
        put('60592c01', 'red', x, -48, 40, turn)
    for x, angle in [(-20, -90), (20, 90)]:
        put('88930', 'dark green', x, -48, 40, spin(UP, angle))

    # A horizontal, two-brick boiler with its white and gold front ring.
    bracket = model.attach('99207', to=engine_floor.stud.near((-10, 0, 10)),
                           by=('hole', 0), orient=ID, color='black')
    forward = spin((1, 0, 0), 90)
    boiler = model.attach('6143', to=bracket.open.near((-10, -30, -4)), by=('hole', 0),
                          orient=forward, color='red')
    boiler2 = model.attach('6143', to=boiler.stud[0], by=('hole', 0),
                           orient=forward, color='red')
    # The chimney bracket grips the upper row of boiler studs.
    chimney_orient = spin(UP, 180) @ spin((1, 0, 0), -90)
    chimney = model.attach('99780', to=boiler2.stud.near((-10, -50, -52)),
                           by=('hole', 1), orient=chimney_orient, color='red')
    face = model.attach('18674', to=chimney.stud[0], by=('hole', 3),
                        orient=forward, color='white')
    model.attach('4740', to=face.open[0], by=('tube', 0), orient=forward,
                 color='pearl gold')
    cap = model.attach('15573', to=chimney.open[0], by=('hole', 2),
                       orient=ID, color='red')
    model.attach('3062b', to=cap.open[0], by=('tube', 0), orient=ID, color='red')

    # Open tender with the original curved green side walls.
    for x in [-30, 30]:
        put('6191', 'dark green', x, -32, 140, turn)

    # Four glazed windows and a raised clerestory on the passenger car.
    for x in [-30, 30]:
        for z in [280, 320]:
            put('60592c01', 'red', x, -48, z, turn)
    put('3031', 'red', 0, -56, 300)
    for x, angle in [(-20, -90), (20, 90)]:
        for z in [260, 340]:
            put('15068', 'dark green', x, -56, z, spin(UP, angle))
    put('3003', 'red', 0, -80, 300)
    for x, angle in [(-20, -90), (20, 90)]:
        put('15068', 'dark green', x, -72, 300, spin(UP, angle))
    put('3633', 'pearl gold', 0, -24, 370)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
