"""A simplified twin-engine Island Hopper, made only from the original stock."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Island Hopper reduced')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # Boat hull: tapered black keel, white waterline, black deck.
    put('3032', 'black', 0, 0, 0, 180)
    put('50303', 'black', 0, 0, -110)
    put('50303', 'black', 0, 0, 110, 180)
    put('2626', 'white', 0, -24, -140)
    put('2626', 'white', 0, -24, 140, 180)
    for x in (-50, 50):
        put('3008', 'white', x, -24, 0, 90)
        put('3666', 'tan', x, -32, 0, 90)
    put('50303', 'black', 0, -32, -130)
    put('50303', 'black', 0, -32, 130, 180)
    put('3020', 'green', 0, -32, 40)

    # Broad red bow and the four cabin windows.
    put('3002', 'red', 0, -56, -110, 90)
    for sign in (-1, 1):
        wedge = '6564' if sign < 0 else '6565'
        put(wedge, 'red', sign * 40, -56, -110)
        put(wedge, 'red', sign * 20, -56, -170)
        for z in (-60, 20, 100):
            put('3004', 'red', sign * 50, -56, z, 90)
        for z in (-20, 60):
            put('2377', 'red', sign * 50, -80, z, sign * 90)
        put('3062b', 'yellow', sign * 30, -56, -70)
    put('3010', 'red', 0, -56, 30)
    put('3008', 'white', 0, -80, 30)
    glass = put('2437', 'trans brown', 0, -88, -90)
    hinge = model.attach('4625', to=glass.open[0], by=('hole', 0), orient=ID, color='light grey')
    model.attach('4213', to=hinge.hinge[0], by=('hinge', 0), orient=spin(UP, 180), color='light grey')

    # Fixed main wings: wide inner panels and the two original tapered tips.
    for sign in (-1, 1):
        put('3032', 'light grey', sign * 80, -88, 0, 90)
        put('30355' if sign < 0 else '30356', 'light grey', sign * 280, -88, 0, sign * 90)
        # A red lower nacelle plate ties the inner panel to the outer wing.
        put('3795', 'red', sign * 140, -88, 0, 90)
        put('3795', 'red', sign * 140, -96, -40)
        engine = put('3700', 'blue', sign * 140, -120, -50)
        put('3023b', 'light grey', sign * 140, -96, 10)
        put('3004', 'red', sign * 140, -120, 10)
        put('2357', 'red', sign * 150, -120, -30, 0 if sign < 0 else 90)
        put('3022', 'tan', sign * 140, -96, 40)
        for dx in (-10, 10):
            put('2743', 'red', sign * 140 + dx, -120, 60, 90)
        put('3795', 'red', sign * 140, -128, 0, 90)
        pin = model.attach('3673', to=engine.socket[0], by=('pin', 0),
                           align=((1, 0, 0), (0, 0, -1)), color='light grey')
        model.attach('30332', to=pin.pin[1], by=('socket', 0),
                     orient=spin((0, 0, 1), 30), color='brown')
        put('2412b', 'brown', sign * 220, -96, 10)

    put('3031', 'light grey', 0, -88, 20)
    for sign in (-1, 1):
        put('3004', 'red', sign * 50, -80, 100, 90)

    # Shortened rising rear fuselage and complete three-surface tail.
    put('32083', 'light grey', 0, -104, 100, 90)
    put('4856', 'red', 0, -56, 210)
    for sign in (-1, 1):
        put('3037', 'light grey', sign * 10, -80, 240, sign * 90)
        put('2413', 'light grey', sign * 90, -88, 280, sign * 90)
        put('3039', 'light grey', sign * 10, -112, 280, sign * 90)
    for sign in (-1, 1):
        put('3010', 'red', sign * 30, -80, 160, 90)
    for x in (-20, 20):
        put('3068a', 'light grey', x, -88, 160)
    put('3068a', 'light grey', 0, -88, 200)
    put('6239', 'black', 0, -120, 290)

    # Two floats. Their bottoms share the hull's ground plane.
    for sign in (-1, 1):
        x = sign * 140
        put('3020', 'green', x, 0, 0, 90)
        put('3003', 'white', x, -24, 0)
        put('3660b', 'white', x, -24, -30)
        put('3660b', 'white', x, -24, 30, 180)
        put('3795', 'red', x, -32, 0, 90)
        for dx in (-10, 10):
            put('4864ap01', 'black', x + dx, -80, 0, 90 if dx < 0 else -90)
    return model


if __name__ == '__main__':
    from brickagent import check
    result = build()
    check(result)
    result.write('model.mpd')
