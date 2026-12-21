"""A compact red tractor and low-loader, built from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Red truck and trailer')
    def put(part, color, x, y, z, rotation=ID):
        return m.add(part, color=color, pose=move(x, y, z) @ rotation)

    # A continuous overlapping plate spine makes the tractor and trailer rigid.
    put('3029', 'black', 0, -8, 60, spin(UP, 90))
    put('2445', 'black', 0, -16, 240, spin(UP, 90))

    put('3035', 'black', 0, -8, 420, spin(UP, 90))

    # Four complete axles; all tires have the same rolling radius.
    for z in (-40, 140, 380, 460):
        axle = put('6249', 'dark bluish grey', 0, 0, z)
        for side in (0, 1):
            rim = m.attach('51377', to=axle.pin[side], by=('socket', 0),
                           orient=spin(UP, -90 if side == 0 else 90),
                           color='metallic silver')
            m.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    put('3003', 'red', 0, -32, -20)

    # Six-stud-wide cab, with two tiers of red side walls.
    put('3032', 'red', 0, -40, -20)
    for x in (-50, 50):
        for y in (-64, -88):
            put('3010', 'red', x, y, -20, spin(UP, 90))
    put('4176', 'trans brown', 0, -136, -30)
    put('4864a', 'trans brown', -50, -136, 0, spin(UP, 90))
    put('4864a', 'trans brown', 50, -136, 0, spin(UP, -90))
    put('3032', 'red', 0, -144, -20)
    put('43710', 'red', 30, -168, 10)
    put('43711', 'red', -30, -168, 10)
    put('3003', 'red', 0, -168, 0)
    put('3039', 'red', 0, -168, -30)

    # Studs facing forward carry the red nose, silver grille and headlights.
    bracket = put('2436a', 'red', 0, -48, -50)
    face = m.attach('3020', to=bracket.open[0], by=('hole', 0),
                    orient=spin((1, 0, 0), 90), color='red')
    for i in (0, 4):
        m.attach('2412b', to=face.stud[i], by=('hole', 0),
                 orient=spin((1, 0, 0), 90), color='metallic silver')
    # The upper row's outer studs are the two lamps.
    for i in (1, 7):
        m.attach('6141', to=face.stud[i], by=('tube', 0), color='trans clear')

    rear_bracket = put('2436a', 'red', 0, -48, 10, spin(UP, 180))
    m.attach('3032', to=rear_bracket.open[0], by=('hole', 19),
             orient=spin((1, 0, 0), -90), color='red')

    # Two tan uprights and long red rails suggest the trailer's loading cradle.
    for x, angle in ((-20, 180), (20, 0)):
        foot = put('30383', 'black', x, -24, 350, spin(UP, angle))
        post = m.attach('44302a', to=foot.hinge[0], by=('hinge', 0),
                        orient=(spin(UP, angle) @ spin((0, 0, 1), 90)), color='tan')
        m.attach('6636', to=post.stud[0], by=('hole', 2),
                 orient=(spin(UP, angle) @ spin((0, 0, 1), 90)) @ spin(UP, 90), color='red')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
