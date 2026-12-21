from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_shell_tanker')
    turn = spin(UP, 90)
    chassis = model.add('3832', color='black', pose=move(0, 0, -20) @ turn)

    # The offset tyres seat around the original complete red wheel hubs.
    for z in (-100, 60):
        model.attach('122c01', to=chassis.hole.near((-10, 8, z-10)),
                     by=('stud', 0), orient=ID, color='black')
        for x in (-30, 30):
            model.add('4084', pose=move(x, 14, z) @ spin(UP, 90 if x > 0 else -90), color='black')

    floor = model.attach('3795', to=chassis.stud.near((-10, 0, -90)),
                         by=('hole', 1), orient=turn, color='yellow')
    cab = model.attach('4211', to=floor.stud.near((-10, -8, -50)),
                       by=('hole', 5), orient=ID, color='red')
    left = model.attach('3821p60', to=cab.stud[0], by=('hole', 0), orient=ID, color='white')
    model.attach('3822p60', to=cab.stud[2], by=('hole', 0), orient=ID, color='white')
    glass = model.attach('3823', to=left.stud[0], by=('hole', 1), orient=ID, color='trans clear')
    model.attach('4213', to=glass.open[0], by=('hole', 0), orient=ID, color='white')
    model.attach('3010', to=glass.hole[0], by=('stud', 0), orient=ID, color='white')

    # A crosswise yellow cradle supports the two long red tank belts.
    support = model.attach('3010', to=floor.stud.near((-10, -8, 10)),
                           by=('hole', 1), orient=ID, color='yellow')
    rails = []
    for side in (-1, 1):
        orient = spin(UP, side * 90)
        rail = model.attach('3460', to=support.stud.near((side*30, -32, 10)),
                            by=('hole', 1), orient=turn, color='red')
        rails.append(rail)
        model.attach('3009', to=rail.stud[0], by=('hole', 0), orient=turn, color='white')
        for z in (20, 100):
            model.add('3037', pose=move(side*10, -88, z) @ orient, color='white')
    # Full-width rear closure also ties the two sides of the tank together.
    model.attach('3001', to=rails[0].stud[6], by=('hole', 0), orient=ID, color='white')
    for z in (20, 100):
        model.add('4032a', pose=move(0, -96, z), color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
