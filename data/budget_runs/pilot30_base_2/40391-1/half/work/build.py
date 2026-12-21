"""Reduced-piece First Order Stormtrooper display relief."""
from brickagent import Assembly, move, spin, check


def build():
    # Work on the panel's stud grid in LDU, then tilt the complete easel.
    panel = Assembly('helmet_panel')

    def put(stem, color, x, y, z, angle=0):
        return panel.add(stem, color=color,
                         pose=move(x, y, z) @ spin((0, 1, 0), angle))

    # Four broad panels tied together by the full-length rear rails.
    for z in (0, -80, -160, -240):
        put('3029', 'white', 0, 0, z)
    for x in (-110, 110):
        put('2465', 'white', x, 8, -120, -90)
    put('6111', 'white', 0, 8, -270)

    # The original red perimeter.
    for x in (-30, 30):
        put('26603', 'red', x, -8, 20)
    put('43723', 'red', 90, -8, 20, -90)
    put('43723', 'red', -100, -8, 10, 180)
    put('63864', 'red', 90, -8, -10, 180)
    put('63864', 'red', -70, -8, 10, -90)
    for x in (-100, 100):
        put('87079', 'red', x, -8, -60, -90)
    for x in (-110, 110):
        for z in (-130, -210):
            put('63864', 'red', x, -8, z, -90)
        put('3023b', 'red', x, -8, -260, -90)
    for x in (-60, 60):
        put('3031', 'red', x, -8, -220)
    put('4477', 'red', 0, -8, -270)

    # Rounded helmet shell: broad outer dome and a raised inner crown.
    put('3795', 'white', 0, -8, -60)
    put('30565', 'white', -60, -24, -20, 180)
    put('30565', 'white', 60, -24, -20, -90)
    put('87079', 'white', 0, -24, -20, -90)
    put('30565', 'white', -40, -32, -20, 180)
    put('30565', 'white', 40, -32, -20, -90)
    put('3832', 'white', 0, -16, -60)

    # Black brow and visor, including the angled outer corners.
    put('3020', 'tan', 0, -8, -100)
    put('2450', 'black', 70, -8, -110, -90)
    put('2450', 'black', -70, -8, -110, 180)
    for x in (-40, 40):
        put('87079', 'black', x, -16, -100)

    # The raised angular nose and cheek outline.
    put('3020', 'tan', 0, -8, -140)
    put('3020', 'tan', 0, -16, -140)
    put('24299', 'white', 60, -16, -140)
    put('24307', 'white', -60, -16, -140)
    put('43722', 'white', -30, -24, -120, 90)
    put('43722', 'white', -30, -24, -160, -90)
    put('43723', 'white', 30, -24, -120, -90)
    put('43723', 'white', 30, -24, -160, 90)
    put('43722', 'white', 100, -16, -130, 180)
    put('43723', 'white', -100, -16, -130, 180)

    # Chin: four wedges describe the characteristic diamond-shaped respirator.
    for x in (-30, 30):
        put('15573', 'black', x, -16, -200, -90)
    put('3795', 'white', 0, -24, -210)
    for stem, x, upper_angle, lower_angle in (
            ('41769', -40, 90, -90), ('41770', 40, -90, 90)):
        put(stem, 'white', x, -32, -190, upper_angle)
        put(stem, 'white', x, -32, -230, lower_angle)
    put('43723', 'white', 90, -16, -240, -90)
    put('43722', 'white', -90, -16, -240, 90)
    for x in (-60, 60):
        put('3666', 'white', x, -16, -270)
    put('3666', 'light bluish grey', 0, -16, -250)
    for x in (-80, 80):
        put('51739', 'black', x, -16, -180)
    put('24299', 'white', 100, -24, -200)
    put('24307', 'white', -100, -24, -200)
    put('24299', 'white', -60, -24, -260, 180)
    put('24307', 'white', 60, -24, -260, 180)
    put('87079', 'white', 0, -24, -260)
    put('6636', 'black', 0, -16, -230)

    # Compact rear easel, retaining both long axles and the curved white foot.
    put('4477', 'white', 0, 8, 30)
    put('3710', 'light bluish grey', 0, 8, 10)
    for x in (-30, 30):
        mount = put('44301a', 'white', x, 16, 20, 90)
        arm = panel.attach('30553', color='white', to=mount.hinge[0],
                           by=('hinge', 0),
                           orient=spin((1, 0, 0), 45) @ spin((0, 1, 0), 180))
        axle = panel.attach('23948', color='light bluish grey',
                            to=arm.cross[0], by=('axle', 0),
                            orient=spin((1, 0, 0), 45) @ spin((0, 1, 0), 90),
                            slide=-100)
        foot = panel.attach('25214', color='white', to=axle.axle[0],
                            by=('cross', 1 if x > 0 else 0),
                            orient=spin((1, 0, 0), 45) @ spin((0, 1, 0), 0 if x > 0 else 90),
                            slide=-102)
        if x < 0:
            left_foot = foot
    panel.attach('32062', color='red', to=left_foot.cross[1],
                 by=('axle', 0), orient=spin((1, 0, 0), 45), slide=-12)

    model = Assembly('Stormtrooper_reduced')
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == '__main__':
    check(build())
