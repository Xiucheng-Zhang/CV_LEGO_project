from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_mail_truck')
    along = spin(UP, 90)
    chassis = model.add('3034', color='black', pose=move(0, 0, 40) @ along)
    model.add('3029', color='white', pose=move(0, -8, 120) @ along)
    model.add('3032', color='red', pose=move(0, -8, -60) @ along)
    model.add('3002', color='red', pose=move(0, -32, -110) @ along)
    glass = model.add('3823', color='trans clear', pose=move(0, -56, -50))
    model.attach('4213', to=glass.open[0], by=('hole', 1), orient=ID, color='white')
    for x in (-30, 30):
        for y in (-32, -56):
            model.add('3008', color='white', pose=move(x, y, 140) @ along)
    model.add('3029', color='white', pose=move(0, -64, 120) @ along)
    for z in (-30, 110):
        axle = model.attach('4600', to=chassis.hole.near((-10, 8, z)), by=('stud', 0), orient=ID, color='light grey')
        for side in (0, 1):
            model.attach('4624', to=axle.hinge[side], by=('hinge', 0), color='light grey')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
