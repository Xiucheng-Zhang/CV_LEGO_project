"""A compact Stormtrooper portrait, built from twenty original pieces."""
from brickagent import Assembly, UP, move, spin


def build():
    panel = Assembly('helmet plaque')
    # Two long plates form the smaller, eight by twelve stud frame.
    panel.add('3029', color='white', pose=move(-40, 0, 0) @ spin(UP, 90))
    panel.add('3029', color='white', pose=move(40, 0, 0) @ spin(UP, 90))
    panel.add('3795', color='white', pose=move(0, 8, 100))
    # Red corners show behind the rounded crown.
    for x in (-40, 40):
        panel.add('3031', color='red', pose=move(x, -8, 60))
    panel.add('30565', color='white', pose=move(-40, -16, 60) @ spin(UP, 180))
    panel.add('30565', color='white', pose=move(40, -16, 60) @ spin(UP, 90))
    for x in (-40, 40):
        panel.add('87079', color='black', pose=move(x, -8, 0))
    # The two sloping edges meet at the centre of the respirator.
    panel.add('43722', color='white', pose=move(-30, -16, -20) @ spin(UP, -90))
    panel.add('43723', color='white', pose=move(30, -16, -20) @ spin(UP, 90))
    panel.add('41769', color='white', pose=move(-40, -8, -60))
    panel.add('41770', color='white', pose=move(40, -8, -60))
    panel.add('3795', color='white', pose=move(0, -16, -100))
    panel.add('63864', color='black', pose=move(10, -16, -70))
    for x in (-70, 70):
        panel.add('63864', color='red', pose=move(x, -8, -50) @ spin(UP, 90))
    # A single hinged axle makes a rear easel leg.
    mount = panel.add('44301a', color='white', pose=move(10, 16, 100) @ spin(UP, -90))
    arm = panel.attach('30553', to=mount.hinge[0], by=('hinge', 0),
                       orient=spin((1, 0, 0), 77) @ spin(UP, 180), color='white')
    panel.attach('23948', to=arm.cross[0], by=('axle', 0), slide=-103,
                 align=((1, 0, 0), (0, 0.974370064785, -0.224951054344)), color='light bluish grey')
    model = Assembly('Stormtrooper portrait')
    model.add(panel, pose=spin((1, 0, 0), 60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
