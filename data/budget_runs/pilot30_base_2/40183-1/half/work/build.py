"""A compact, two-storey Bricktober town hall with its clock and portico."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Compact Bricktober Town Hall')

    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    put('3036', 'black', -10, 0, -20, 90)

    # The masonry foundation and a pair of interlocking floor plates.
    for x in (-40, 20):
        put('3622', 'light bluish grey', x, -24, 30, 90)
    for z in (10, 50):
        put('32000', 'light bluish grey', -10, -24, z)
    for x in (-30, 10):
        put('3021', 'tan', x, -32, 30, 90)

    # Two broad glazed side windows per storey replace the tiny plate windows.
    for y in (-56, -88):
        for x in (-40, 20):
            put('3065', 'trans clear', x, y, 20, 90)
            put('3005', 'tan', x, y, 50)
        put('3003', 'tan', -10, y, 40)
        put('3004', 'tan', -10, y, 10)
        for x in (-30, 10):
            put('3021', 'white', x, y - 8, 30, 90)

    # Copper-green roof edging around the central clock tower.
    for x in (-40, 20):
        for z in (10, 30):
            put('54200', 'sand green', x, -96, z, -90 if x == -40 else 90)
    for x in (-40, -20, 0, 20):
        put('54200', 'sand green', x, -96, 50, 180)

    for z in (10, 30):
        put('3004', 'tan', -10, -120, z)
    put('3022', 'tan', -10, -128, 20)
    clock_wall = put('11211', 'tan', -10, -152, 10)
    for x in (-20, 0):
        put('3005', 'tan', x, -152, 30)
    put('3022', 'tan', -10, -160, 20)
    put('30367b', 'light bluish grey', -10, -184, 20)
    clock_rotation = Pose(rot=(0, 0, 1, 1, 0, 0, 0, 1, 0))
    m.attach('4150p03', color='white', to=clock_wall.open[0],
             by=('hole', 0), orient=clock_rotation)

    # A white columned portico with a small green pediment.
    for x in (-30, 10):
        put('3021', 'tan', x, -8, -30, 90)
    put('15332', 'white', -10, -56, -30)
    for x in (-30, 10):
        put('32028', 'white', x, -64, -30)
    for x in (-40, 20):
        put('54200', 'sand green', x, -64, -30, -90 if x == -40 else 90)
    for x in (-20, 0):
        put('6141', 'light bluish grey', x, -72, -30)
        put('54200', 'sand green', x, -72, -30, -90 if x == -20 else 90)

    # Front plaza, flower beds, and the original little street lamp.
    for x in (-50, 30):
        put('3023b', 'green', x, -8, -90)
    put('2412b', 'white', -10, -8, -90)
    put('64644', 'black', -60, -48, -90)
    for x in (-60, -40, -20, 0, 20, 40):
        put('3070b', 'light bluish grey', x, -8, -70)
    for x in (-60, 40):
        put('3794b', 'light bluish grey', x, -8, -40, 90)
        put('33291', 'bright green', x, -16, -40, 45)
        put('6141', 'red', x, -24, -40)
    for x in (-30, 10):
        put('3023b', 'tan', x, -16, -50)
    for x in (-40, 20):
        put('3024', 'white', x, -24, -50)
        put('33320', 'dark bluish grey', x, -24, -50, -45 if x == -40 else 45)
    for x in (-60, 40):
        put('3710', 'light bluish grey', x, -8, 20, 90)
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
