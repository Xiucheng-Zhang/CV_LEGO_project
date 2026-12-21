"""A 39-piece Stormtrooper relief with a folding display stand."""
from brickagent import Assembly, UP, move, spin


def build():
    panel = Assembly('Stormtrooper panel')
    def put(part, x, y, z, color='white', turn=0):
        return panel.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # Four broad plates, tied together by the two full-height rear rails.
    for z in (0, -80, -160, -240):
        put('3029', 0, 0, z)
    for x in (-110, 110):
        put('2465', x, 8, -120, turn=90)

    # The stand uses the original locking hinges and twin Technic axles.
    lean = spin((1, 0, 0), 45)
    axle_orientation = lean @ spin(UP, -90)
    put('4477', 0, 8, 30)
    elbows = []
    for x in (-30, 30):
        hinge = put('44301a', x, 16, 20, turn=-90)
        arm = panel.attach('30553', to=hinge.hinge[0], by=('hinge', 0),
                           orient=lean @ spin(UP, 180), color='white')
        leg = panel.attach('23948', to=arm.cross[0], by=('axle', 0),
                           orient=axle_orientation, slide=-100,
                           color='light bluish grey')
        elbow = panel.attach('25214', to=leg.axle[0],
                            by=('cross', 0 if x < 0 else 1),
                            orient=axle_orientation if x < 0 else lean,
                            slide=-101.0, color='white')
        elbows.append(elbow)
    panel.attach('32062', to=elbows[1].cross[0], by=('axle', 0),
                 orient=lean, slide=12, color='red')

    # Red frame glimpses, rounded crown, and a wide dark visor.
    for x in (-100, 100):
        put('87079', x, -8, -60, 'red', 90)
    for x in (-40, 40):
        put('3031', x, -8, 0, 'red')
    put('30565', -40, -16, -20, turn=180)
    put('30565', 40, -16, -20, turn=90)
    for x in (-40, 40):
        put('87079', x, -8, -100, 'black')

    # Raised angular nose, on two grey support plates.
    for x in (-30, 30):
        put('11212', x, -8, -150, 'light bluish grey')
    for part, x, z, turn in (
        ('43722', -30, -120, -90), ('43723', 30, -120, 90),
        ('43722', -30, -160, 90), ('43723', 30, -160, -90),
    ):
        put(part, x, -16, z, turn=turn)
    put('65426', -80, -8, -160, 'black')
    put('65429', 80, -8, -160, 'black')

    # Flared lower face and the central dark respirator.
    for x in (-60, 60):
        put('3795', x, -8, -220)
    for part, x, z, turn in (
        ('41769', -40, -200, -90), ('41770', 40, -200, 90),
        ('41769', -40, -240, 90), ('41770', 40, -240, -90),
    ):
        put(part, x, -16, z, turn=turn)
    put('63864', 10, -24, -230, 'black')

    model = Assembly('Stormtrooper display')
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
