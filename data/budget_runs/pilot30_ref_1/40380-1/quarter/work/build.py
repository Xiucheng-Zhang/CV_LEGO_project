"""A compact Easter sheep: broad fleece panels replace individual wool studs."""
from brickagent import Assembly, ID, Pose, move, spin, UP


def build():
    m = Assembly('Easter sheep')
    front = Pose((1, 0, 0, 0, 0, -1, 0, 1, 0))
    back = Pose((1, 0, 0, 0, 0, 1, 0, -1, 0))
    left = Pose((0, 1, 0, 1, 0, 0, 0, 0, -1))
    right = Pose((0, -1, 0, 1, 0, 0, 0, 0, 1))

    def put(part, color, xyz, orient=ID):
        return m.add(part, color=color, pose=move(*xyz) @ orient)

    # A single base and two short grey legs.
    base = put('3958', 'black', (0, 32, 0))
    for x in (-30, 30):
        put('3004', 'light bluish grey', (x, 8, 0), spin(UP, 90))
    put('3031', 'white', (0, 0, 0))

    # The side and rear fleece plates bridge the two courses of SNOT bricks.
    for y in (-40, -100):
        for z, angle in ((-30, 0), (30, 180)):
            for x in (-20, 20):
                if y == -100 and (z == 30 or x == 20):
                    continue
                put('22885', 'white' if y == -40 else 'tan', (x, y, z), spin(UP, angle))
        for x, angle in ((-30, -90), (30, 90)):
            put('22885', 'white', (x, y, 0), spin(UP, angle))
    sides = [put('3031', 'white', (-48, -60, 0), left)]
    sides.append(put('3020', 'white', (48, -60, 20), right))
    put('3020', 'white', (48, -60, -20), right)
    put('3031', 'white', (0, -60, 48), back)
    cap = put('3020', 'white', (0, -108, -20))
    put('3020', 'white', (0, -108, 20))
    put('3022', 'white', (0, -20, -48), front)

    # Broad grey face, printed eyes and a projecting nose with two nostrils.
    face_rot = Pose((0, 0, -1, -1, 0, 0, 0, 1, 0))
    for x in (-20, 20):
        put('3021', 'light bluish grey', (x, -70, -48), face_rot)
    put('87079', 'light bluish grey', (0, -80, -56), front)
    for x in (-30, 30):
        put('98138pz1', 'black', (x, -50, -56), front)
    put('85984', 'light bluish grey', (0, -50, -48), Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0)))
    put('34103', 'light bluish grey', (0, -30, -56), front)

    # Curved ears attach directly to the fleece panels.
    for side, x, rot in ((sides[0], -48, Pose((0,1,0,0,0,1,1,0,0))),
                         (sides[1], 48, Pose((0,-1,0,0,0,1,-1,0,0)))):
        m.attach('11477', to=side.stud.near((x, -90, 10)), by=('hole', 1), orient=rot, color='light bluish grey')
    forelock = m.attach('3022', to=cap.stud.near((-10, -108, -30)), by=('hole', 1), orient=ID, color='white')
    m.attach('49307', to=forelock.stud.near((-10, -116, -50)), by=('hole', 0), color='white')
    m.attach('15429', to=forelock.stud.near((10, -116, -50)), by=('hole', 0), orient=spin(UP, 180), color='white')

    # The garden wings overlap the base by one stud, joining the whole display.
    put('30565', 'lime', (-80, 24, 20), spin(UP, 90))
    put('30565', 'lime', (80, 24, 20))
    # Two three-piece Easter eggs.
    for x, z, lower, stripe, upper in ((110, 50, 'yellow', 'orange', 'medium azure'),
                                      (90, 10, 'red', 'dark purple', 'dark turquoise')):
        egg = put('24947', lower, (x, -8, z))
        band = m.attach('4032a', to=egg.open[0], by=('hole', 0), orient=ID, color=stripe)
        m.attach('30367b', to=band.stud[0], by=('hole', 0), orient=ID, color=upper)

    # Four coral petals make the tulip recognizable with a small part budget.
    stem = put('3062b', 'green', (-90, 0, 30))
    leaves = m.attach('32607', to=stem.open[0], by=('tube', 0), color='bright green')
    flower = m.attach('4733', to=leaves.open[0], by=('hole', 0), color='lime')
    for xyz, rot in (
        ((-100,-32,30), (0,1,0,0,0,-1,-1,0,0)),
        ((-90,-32,20), (1,0,0,0,0,-1,0,1,0)),
        ((-80,-32,30), (0,-1,0,0,0,-1,1,0,0)),
        ((-90,-32,40), (-1,0,0,0,0,-1,0,-1,0)),
    ):
        put('11477', 'coral', xyz, Pose(rot))
    m.attach('6141', to=flower.open[0], by=('tube', 0), color='orange')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
