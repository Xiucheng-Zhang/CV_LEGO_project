from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Miniature Bricktober Theater')
    base = model.add('3020', color='light bluish grey')
    sides = []
    for x in (-30, 30):
        wall = model.attach('98283', to=base.stud.near((x, 0, -10)),
                            by=('hole', 0), orient=spin(UP, 90), color='dark tan')
        wall = model.attach('98283', to=wall.stud[0], by=('hole', 0),
                            orient=spin(UP, 90), color='dark tan')
        sides.append(wall)
    door = model.attach('3065', to=base.stud.near((-10, 0, -10)),
                        by=('hole', 0), orient=ID, color='trans clear')
    model.attach('3065', to=door.stud[0], by=('hole', 0), orient=ID, color='trans clear')
    marquee = model.attach('3710', to=sides[0].stud[0], by=('hole', 0),
                            orient=ID, color='white')
    roof = model.attach('3710', to=sides[0].stud[1], by=('hole', 0), orient=ID, color='dark blue')
    holder = model.attach('87087', to=marquee.stud[1], by=('hole', 0), orient=ID, color='white')
    vertical = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    sign = model.attach('3710', to=holder.open[0], by=('hole', 2), orient=vertical, color='white')
    for stud in sign.stud:
        model.attach('6141', to=stud, by=('tube', 0), orient=vertical, color='trans yellow')
    tower = model.attach('3004', to=roof.stud[1], by=('hole', 0), orient=ID, color='medium blue')
    model.attach('3004', to=tower.stud[0], by=('hole', 0), orient=ID, color='medium blue')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
