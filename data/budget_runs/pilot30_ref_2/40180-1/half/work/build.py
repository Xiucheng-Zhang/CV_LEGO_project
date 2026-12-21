"""A compact Bricktober theater, retaining the marquee and stepped roof."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly('Bricktober theater - reduced')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # One shared foundation and a thin perimeter plinth.
    put('3036', 'black', -10, 0, -10, 90)
    for x in (-60, 40):
        put('3710', 'light bluish grey', x, -8, 10, 90)
    put('3666', 'light bluish grey', -10, -8, 60)
    put('3710', 'light bluish grey', -10, -8, 0)

    # Ground-floor glazing and gray rear walls.
    for x in (-40, 20):
        put('3622', 'dark bluish grey', x, -32, 60)
        put('3065', 'trans clear', x, -32, -10, 90)
    for x in (-60, 40):
        put('32000', 'dark bluish grey', x, -32, 30, 90)
        put('3005', 'trans clear', x, -32, 0)
        put('3710', 'dark blue', x, -40, 10, 90)
    put('3666', 'dark blue', -10, -40, 60)
    put('3710', 'dark bluish grey', -10, -40, 0)

    # A complete masonry belt, tied together by the floor above.
    for x in (-60, 40):
        for z in (10, 50):
            put('98283', 'dark tan', x, -64, z, 90)
    for x in (-30, 10):
        put('98283', 'dark tan', x, -64, 60)
        put('3004', 'medium blue', x, -64, 0)
    for x in (-50, -10, 30):
        put('3020', 'light bluish grey', x, -72, 30 if x == -10 else 10, 90)

    # Set-back top floor, with the white cornice visible behind it.
    for x in (-50, -10, 30):
        put('98283', 'dark tan', x, -96, 40)
        put('2412b', 'white', x, -80 if x == -10 else -72, 60)
    for x in (-50, 30):
        put('98283', 'dark tan', x, -96, -20)
        put('87079', 'dark blue', x, -104, 10, 90)
    for x in (-60, 40):
        put('3065', 'trans clear', x, -96, 10, 90)
    put('3004', 'medium blue', -10, -96, 0)
    put('3068b', 'dark blue', -10, -104, 30)

    # Projecting white entrance canopy.
    put('3020', 'light bluish grey', -10, -40, -30)
    for z in (-40, -20):
        put('3710', 'white', -10, -48, z)

    # Tall white sign, four yellow bulbs, and rounded art-deco crown.
    put('3794b', 'medium blue', -10, -56, -20)
    lower = put('87087', 'white', -10, -80, -20)
    put('3024', 'white', -10, -88, -20)
    put('3024', 'white', -10, -96, -20)
    put('87087', 'white', -10, -120, -20)
    put('3004', 'medium blue', -10, -120, 0)
    put('3023b', 'light bluish grey', -10, -128, 0)
    put('3794b', 'medium blue', -10, -136, 0)
    put('6091', 'white', -10, -152, 0)
    put('3070b', 'white', -10, -152, 0)
    vertical = Pose(rot=(0,0,1, 1,0,0, 0,1,0))
    sign = model.attach('3710', color='white', to=lower.open[0],
                        by=('hole', 3), orient=vertical)
    for stud in sign.stud:
        model.attach('6141', color='trans yellow', to=stud,
                     by=('tube', 0), orient=vertical)

    # Red carpet and the paired planters on the forecourt.
    for x in (-20, 0):
        put('3069b', 'red', x, -8, -30, 90)
    for x in (-50, 30):
        put('3023b', 'green', x, -8, -80)
    for x in (-40, 20):
        pot = put('6141', 'dark purple', x, -8, -40)
        model.attach('33291', color='bright green', to=pot.stud[0],
                     by=('tube', 0), orient=spin(UP, 45))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
