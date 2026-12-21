"""A reduced, stud-connected version of the red helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('helicopter')

    def add(part, xyz, color='red', turn=0):
        return m.add(part, color=color, pose=move(*xyz) @ spin(UP, turn))

    add('3036', (0, 0, 0))
    # Broad glazing and a two-brick-high cabin.
    for z in (-40, 0, 40):
        add('3678a', (-50, -48, z), 'trans clear', -90)
    add('3939', (-10, -72, 0), 'trans clear', -90)
    add('3939', (10, -72, 0), 'trans clear', 90)
    for z in (-50, 50):
        add('3004', (-20, -24, z), 'trans clear')
        add('3010p04', (40, -24, z), 'light grey', 180 if z == 50 else 0)
        add('3004', (-20, -48, z))
        add('3004', (20, -48, z))
        add('3039', (50, -48, 40 if z > 0 else -40), turn=90)
    add('3001', (60, -24, 0), turn=-90)
    add('3001', (60, -48, 0))

    # Splayed grey legs and two long red skids.
    for sign in (-1, 1):
        for x in (-30, 30):
            add('3040a', (x, 8, sign*50), 'light grey', 180 if sign == 1 else 0)
        add('3008', (0, 32, sign*70))
        add('3666', (-40, 56, sign*70), 'light grey')
        add('3710', (60, 56, sign*70), 'light grey')

    # Two studs wide along the tail; overlapping plate ties the end together.
    for z in (-10, 10):
        add('3008', (140, -72, z))
    add('3020', (240, -48, 0))
    add('3004', (270, -72, 0), turn=90)
    add('3022', (260, -80, 0))
    tail_cap = add('3004', (270, -104, 0), turn=90)
    add('3298', (250, -104, 0), turn=-90)
    add('3024', (270, -112, 10), 'trans yellow')
    add('3665a', (230, -40, -10), turn=-90)
    add('3665a', (250, -16, -10), turn=-90)
    add('3020', (260, -40, -40), turn=90)
    m.attach('3461', to=tail_cap.stud.near((270, -104, -10)),
             by=('hole', 9), orient=ID, color='yellow')

    # Mast and main rotor, fixed on a central stud.
    add('3004', (70, -96, 0), turn=90)
    add('3003', (60, -120, 0))
    add('3747a', (90, -96, 0), turn=90)
    add('3298', (90, -120, 0), turn=90)
    hub = add('3024', (70, -128, -10), 'light grey')
    rotor = Assembly('main_rotor')
    rotor_hub = rotor.add('3461', color='yellow')
    for sign in (-1, 1):
        rotor.add('3666', color='red', pose=move(sign*70, -28, 0))
        rotor.add('3460', color='red', pose=move(sign*210, -28, 0))
        rotor.add('3795', color='red', pose=move(sign*110, -20, 10))
        rotor.add('3020', color='red', pose=move(sign*210, -20, 10))
        rotor.add('3020', color='red', pose=move(sign*290, -20, 10))
        rotor.add('3023b', color='light grey', pose=move(sign*310, -28, 0))
    m.attach(rotor, to=hub.stud[0], by=rotor_hub.hole[9],
             orient=spin(UP, 30))
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
