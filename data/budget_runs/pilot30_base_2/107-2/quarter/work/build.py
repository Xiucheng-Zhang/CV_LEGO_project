from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced mail truck')
    along = spin(UP, 90)

    # Narrow longitudinal beams keep the body above the tires.
    model.add('3009', color='white', pose=move(-10, -24, 0) @ along)
    model.add('3009', color='white', pose=move(-10, -24, 220) @ along)
    for z in (-60, 260):
        axle = model.add('4600', color='light grey', pose=move(0, 0, z))
        for i in range(2):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            model.add('4084', pose=rim.pose, color='black')

    model.add('3032', color='red', pose=move(0, -32, -20) @ along)
    model.add('3002', color='red', pose=move(0, -56, -50) @ along)
    model.add('3823', color='trans clear', pose=move(0, -104, -10))
    model.add('3010', color='red', pose=move(0, -56, 50))
    holder = model.add('4214', color='white', pose=move(0, -104, 50))
    model.attach('4213', to=holder.hinge[0], by=('hinge', 0), orient=ID, color='white')
    model.add('4175', color='light grey', pose=move(0, -64, -70))

    model.add('3029', color='white', pose=move(0, -32, 160) @ along)
    for y in (-56, -80, -104, -128):
        for x in (-30, 30):
            model.add('3008', color='white', pose=move(x, y, 180) @ along)
    model.add('3032', color='white', pose=move(0, -136, 140) @ along)
    model.add('3031', color='white', pose=move(0, -136, 240) @ along)
    model.add('3001p0d', color='white', pose=move(0, -56, 280) @ spin(UP, 180))
    back = model.add('3853', color='white', pose=move(0, -128, 270) @ spin(UP, 180))
    for i, angle in ((0, -90), (5, 90)):
        model.attach('3856', to=back.hinge[i], by=('hinge', 0), orient=spin(UP, angle), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
