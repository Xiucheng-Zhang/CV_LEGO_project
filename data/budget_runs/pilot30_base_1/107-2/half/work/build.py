from brickagent import Assembly, ID, move, spin, UP


def build():
    model = Assembly('Compact mail semi truck')
    long = spin(UP, 90)
    back = spin(UP, 180)
    def put(part, color, x, y, z, rot=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ rot)
    def axle(z):
        mount = put('4600', 'light grey', 0, -8, z)
        for i in range(2):
            rim = model.attach('4624', to=mount.hinge[i], by=('hinge', 0), color='light grey')
            model.add('4084', pose=rim.pose, color='black')
        return mount

    # The overlapping plates replace the original multi-layer chassis.
    put('3034', 'black', 0, -16, 50, long)
    put('3034', 'black', 0, -24, 10, long)
    put('3022', 'black', 0, -16, -70)
    axle(-70)
    axle(90)
    put('3788', 'red', 0, -40, -70, back)
    put('3032', 'red', 0, -32, 10, long)
    put('3010', 'red', 0, -56, 40)
    put('3010', 'red', 0, -56, -40)
    put('3002', 'red', 0, -56, -80, long)
    put('3822', 'red', 30, -56, -20)
    put('3821', 'red', -30, -56, -20)
    for x in (-30, 30):
        put('3023b', 'blue', x, -64, -30, long)
        put('4085a', 'blue', x, -64, 40, back)
    put('3021', 'blue', 0, -64, -60, long)
    put('3823', 'trans clear', 0, -112, -20)
    put('4214', 'white', 0, -112, 40)
    put('4213', 'white', 0, -120, 10)
    put('4175', 'light grey', 0, -64, -100)
    put('3068b', 'white', 0, -72, -90)
    put('3069b', 'white', 0, -72, -60)
    for x in (-30, 30):
        put('3024', 'trans yellow', x, -128, -20)
    # Headlights attach to the two small sideways lamp brackets.
    for x, rotation in ((-10, spin(UP, -90)), (10, spin(UP, 90))):
        bracket = put('4081a', 'red', x, -32, -100, rotation)
        target = min(bracket.open, key=lambda c: c.at[2])
        model.attach('6141', to=target, by=('tube', 0), color='trans yellow')
    # Retain the driver's steering wheel inside the openable cab.
    put('3829c01', 'red', 0, -40, -20)
    put('3680c01', 'light grey', 0, -32, 90)

    # Shortened, three-brick-high box trailer with solid white side walls.
    put('3029', 'white', 0, -40, 210, long)
    for y in (-64, -88, -112):
        for x in (-30, 30):
            put('3008', 'white', x, y, 190, long)
            put('3009', 'white', x, y, 330, long)
        put('3004' if y == -88 else '3010', 'white', 0, y, 100, back)
    put('3001p0d', 'white', 0, -40, 390, back)
    put('3853', 'white', 0, -112, 400, back)
    put('3856', 'white', 40, -112, 412, spin(UP, -90))
    put('3856', 'white', -40, -112, 412, spin(UP, 90))
    put('3029', 'white', 0, -120, 210, long)
    put('3031', 'white', 0, -120, 370)
    axle(330)
    put('3062b', 'black', -10, -32, 320)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
