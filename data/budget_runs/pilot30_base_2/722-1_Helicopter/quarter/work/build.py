from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Helicopter')
    front = spin(UP, -90)
    cross = spin(UP, 90)
    base = m.add('3036', color='red')

    # Long skids, each tied to the floor by a two-stud pedestal.
    for z in (-50, 50):
        m.add('3004', pose=move(0, 8, z), color='red')
        m.add('3008', pose=move(0, 32, z), color='red')

    # The three tall transparent slopes retain the full six-stud windscreen.
    for z in (-40, 0, 40):
        m.add('3678a', pose=move(-50, -48, z) @ front, color='trans clear')
    for z in (-50, 50):
        m.add('3010p04', pose=move(20, -24, z) @ (ID if z < 0 else spin(UP, 180)), color='light grey')
        m.add('3010', pose=move(40, -48, z), color='red')
    m.add('3939', pose=move(-10, -72, 0) @ front, color='trans clear')
    roof = m.add('3795', pose=move(20, -56, 0) @ cross, color='red')
    engine = m.attach('3003', to=roof.stud.near((10, -56, -10)), by=('hole', 0), orient=ID, color='red')

    boom = m.add('3795', pose=move(60, -88, 0), color='red')
    m.add('3298', pose=move(50, -112, 0) @ cross, color='red')
    tails = []
    for z in (-10, 10):
        tails.append(m.add('3008', pose=move(180, -80, z), color='red'))
    mast = m.attach('3005', to=boom.stud[0], by=('hole', 0), color='red')
    rotor = m.attach('3461', to=mast.stud[0], by=('hole', 9), orient=spin(UP, 30), color='yellow')
    for target, hole in ((0, 7), (7, 0)):
        blade = m.attach('3460', to=rotor.stud[target], by=('hole', hole), orient=spin(UP, 30), color='red')
        end = blade.stud[0 if target == 0 else 7]
        m.attach('3020', to=end, by=('hole', 6 if target == 0 else 0), orient=spin(UP, 30), color='red')

    # A lower tail fin and a compact horizontal mounting for the yellow rotor.
    m.add('3039', pose=move(250, -56, 0) @ cross, color='red')
    holder = m.add('3022', pose=move(240, -88, 0), color='red')
    m.attach('3461', to=holder.stud[3], by=('hole', 9), color='yellow')
    m.attach('3024', to=holder.stud[0], by=('hole', 0), color='trans yellow')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
