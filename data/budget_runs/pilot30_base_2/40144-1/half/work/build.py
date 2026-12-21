"""Reduced Bricktober store: structural walls double as the roof supports."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly('Bricktober compact store')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # The two original foundation plates are tied together by the facade.
    put('3030', 'black', 10, 0, 50)
    put('3030', 'black', 10, 0, -30)

    # Lower rear and service walls, with one small translucent rear window.
    put('3010', 'white', 10, -24, 80)
    put('2877', 'dark bluish grey', -50, -24, 80, 180)
    for x in (-80, 80, 100):
        put('3005', 'white', x, -24, 80)
    for y in (-8, -16):
        put('3024', 'trans clear', 60, y, 80)
    put('3024', 'yellow', 60, -24, 80)
    for x in (-80, 100):
        put('32000', 'white', x, -24, 30, 90)
    # Entrance piers and recessed glass door.
    for x in (-60, 80):
        put('3004', 'blue', x, -24, 10, 90)
    for x in (-20, 40):
        put('3005', 'yellow', x, -24, -20)
    put('3023b', 'red', 10, -8, 0)
    put('3023b', 'trans clear', 10, -16, 0)
    put('3069b', 'red', 10, -24, 0)
    put('2431', 'yellow', 10, -32, -20)

    # White ledge and continuous blue belt.
    for x in (-70, 90):
        put('3020', 'white', x, -32, 50, 90)
    put('3795', 'white', 10, -32, 70)
    for x in (-50, 70):
        put('3023b', 'blue', x, -32, 0)
    put('3023b', 'blue', 10, -40, 80)
    for x in (-80, 100):
        put('3023b', 'blue', x, -40, 50, 90)
    for x in (-50, 70):
        put('3710', 'blue', x, -40, 80)
    put('3666', 'blue', 10, -40, 0)
    put('2420', 'blue', 80, -40, 20, -90)
    put('2420', 'blue', -60, -40, 20, 180)

    # Broad white upper walls.
    for x in (-30, 50):
        put('3010', 'white', x, -64, 80)
    for x in (-80, 100):
        put('3010', 'white', x, -64, 50, 90)

    # The roof tiles tie the roof bricks together; side ledges stay smooth.
    for x in (-80, 100):
        put('63864', 'white', x, -72, 40, 90)

    # Blue front with the narrow red shop sign.
    put('3710', 'blue', 10, -48, 0)
    put('2420', 'blue', -60, -48, 0)
    put('2420', 'blue', 80, -48, 0, 90)
    for x in (-60, 80):
        put('3023b', 'blue', x, -56, 10, 90)
    for x in (-30, 10, 50):
        put('32028', 'red', x, -56, 0)
    for x in (-30, 50):
        put('3710', 'blue', x, -64, 0)

    # Smooth, full-size blue roof.
    for z in (0, 60):
        put('30414', 'blue', 10, -88, z)
    for x in (-50, 70):
        put('3001', 'blue', x, -88, 30, 90)
    for x in (-30, 50):
        for z in (10, 50):
            put('87079', 'blue', x, -96, z)
    from brickagent import Pose
    model.add('2431', color='blue', pose=Pose((1,0,0,0,0,-1,0,1,0),(10,-78,-18)))

    # Retain the trees, street post, lawns and approach to the yellow doorway.
    for x in (-80, 100):
        put('6141', 'reddish brown', x, -8, 0)
        put('59900', 'green', x, -32, 0)
    for x in (-60, 80):
        put('3623', 'green', x, -8, -60)
    put('64644', 'black', 100, -48, -60)
    for z in (-40, -60):
        put('3069b', 'tan', 10, -8, z)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
