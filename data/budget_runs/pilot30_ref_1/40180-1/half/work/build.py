"""A compact Bricktober theater retaining the illuminated Art Deco facade."""
from brickagent import Assembly, Pose, move, spin, UP


def build():
    model = Assembly('Compact Bricktober Theater')

    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # Six by eight foundation, with an open forecourt.
    put('3036', 'black', -10, 0, -10, 90)

    # Ground-floor glazing and masonry. Large bricks replace the original
    # stacked plate courses; the rear wall ties both side walls together.
    for x in (-40, 20):
        put('3622', 'dark bluish grey', x, -24, 60)
    for x in (-60, 40):
        put('32000', 'dark bluish grey', x, -24, 30, 90)
        put('4070', 'tan', x, -24, -20)
    for x in (-50, 30):
        put('3065', 'trans clear', x, -24, 0)
    for x in (-40, 20):
        put('3005', 'trans clear', x, -24, -20)
    for x in (-60, 40):
        put('3710', 'dark blue', x, -32, 10, 90)
    put('3666', 'dark blue', -10, -32, 60)

    # Middle masonry course, with the white projecting marquee at the front.
    for x, turn in ((-60, -90), (40, 90)):
        for z in (10, 50):
            put('98283', 'dark tan', x, -56, z, turn)
        put('4070', 'tan', x, -56, -20)
    for x in (-30, 10):
        put('98283', 'dark tan', x, -56, 60)
    put('3020', 'light bluish grey', -10, -32, -30)
    for z in (-40, -20):
        put('3710', 'white', -10, -40, z)
    put('2431', 'light bluish grey', -10, -48, -40)
    for x in (-40, 20):
        put('3005', 'trans clear', x, -64, -20)

    # The broad floor joins the front and rear and carries the upper windows.
    for x in (-50, -10, 30):
        put('3020', 'light bluish grey', x, -64, 30, 90)
    for x in (-50, -10, 30):
        put('98283', 'dark tan', x, -88, 40)
    for x in (-50, 30):
        put('98283', 'dark tan', x, -88, -20, 180)
    for x in (-60, 40):
        put('3065', 'trans clear', x, -88, 10, 90)
    for x in (-50, 30):
        put('87079', 'dark blue', x, -96, 10, 90)
    for x in (-20, 0):
        put('3004', 'medium blue', x, -88, 10, 90)
    put('3068b', 'dark blue', -10, -96, 30)
    put('3023b', 'dark tan', -10, -96, 0)
    put('3004', 'medium blue', -10, -120, 0)
    put('3023b', 'light bluish grey', -10, -128, 0)
    put('3794b', 'medium blue', -10, -136, 0)

    # Offset sign spine and curved crown. The front plate joins both side studs.
    put('3023b', 'dark tan', -10, -48, -20)
    put('3794b', 'medium blue', -10, -56, -20)
    put('87087', 'white', -10, -80, -20)
    put('3024', 'white', -10, -88, -20)
    put('3024', 'white', -10, -96, -20)
    put('87087', 'white', -10, -120, -20)
    put('6091', 'white', -10, -152, 0)
    put('3070b', 'white', -10, -152, 0)
    sign_pose = Pose(rot=(0, 0, 1, 1, 0, 0, 0, 1, 0), t=(-10, -90, -38))
    model.add('3710', color='white', pose=sign_pose)
    for y in (-120, -100, -80, -60):
        model.add('6141', color='trans yellow',
                  pose=Pose(rot=(0, 0, 1, 1, 0, 0, 0, 1, 0), t=(-10, y, -46)))

    # A red carpet, paired planters, grass and the original street bollard.
    for x in (-50, 30):
        put('3023b', 'green', x, -8, -80)
    put('3069b', 'red', -10, -8, -60)
    for x in (-40, 20):
        put('6141', 'dark purple', x, -8, -40)
        put('33291', 'bright green', x, -16, -40, 45)
    put('64644', 'black', -60, -48, -80, 90)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
