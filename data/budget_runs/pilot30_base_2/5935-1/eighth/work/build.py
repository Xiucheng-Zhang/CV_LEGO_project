from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('Island Hopper — 24 piece study')
    def add(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))

    # The two boat shells form the white belly; long rails tie them together.
    add('2626', 'white', 0,0,-100)
    add('2626', 'white', 0,0,100,180)
    for x in (-30,30):
        add('3008', 'white', x,-24,0,90)
    add('3032', 'light grey', 0,-32,40)

    # Full-size tapered wings and a plate tying their roots together.
    add('30355', 'light grey', -140,-40,40,-90)
    add('30356', 'light grey', 140,-40,40,90)
    add('3031', 'light grey', 0,-48,40)

    # Two red engine pods with freely turning three-bladed propellers.
    for x in (-140,140):
        engine = add('3700','blue',x,-64,10)
        pin = model.attach('3673', to=engine.socket[0], by=('pin',0),
                           orient=spin(UP,-90), slide=6, color='light grey')
        model.attach('30332', to=pin.pin[1], by=('socket',0),
                     orient=spin((0,0,1),180), slide=-14, color='brown')
        add('3795','red',x,-72,40,90)

    # A broad sloping spine carries both horizontal stabilizers and the fin.
    add('32083', 'light grey', 0,-72,100)
    add('2413', 'light grey', -90,-80,140,-90)
    add('2413', 'light grey', 90,-80,140,90)
    add('6239', 'black', 0,-88,150)

    # Broad red bow and the original amber cockpit glazing.
    add('6564', 'red', -20,-24,-130)
    add('6565', 'red', 20,-24,-130)
    add('2437', 'trans brown', 0,-56,-90)
    add('4213', 'light grey', 0,-64,-60)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
