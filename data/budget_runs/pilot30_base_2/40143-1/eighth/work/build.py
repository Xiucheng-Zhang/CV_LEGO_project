"""A 26-piece miniature of the Bricktober bakery."""
from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly('Compact Bricktober Bakery')
    base = model.add('3035', color='black')

    # Ground-floor masonry flanks an open shop entrance.
    for x in (-3.5, 3.5):
        model.attach('98283', to=base.stud.near((x*20, 0, 10)),
                     by=('hole', 0), orient=spin(UP, 90), color='sand green')

    # Two long bands bridge the ground-floor supports.
    for x in (-2, 2):
        model.add('3710', pose=at(x=x, y=-4, z=.5), color='dark blue')

    # Narrow piers leave open window bays on both upper stories.
    for x in (-3.5, 3.5):
        model.add('4216', pose=at(x=x, y=-7, z=1) @ spin(UP, 90), color='sand blue')
    sign = model.add('11211', pose=at(y=-7, z=.5), color='tan')
    model.add('3034', pose=at(y=-8, z=1), color='white')
    for x in (-3.5, -.5, 3.5):
        model.add('4216', pose=at(x=x, y=-11, z=1) @ spin(UP, 90), color='sand blue')
    model.add('3034', pose=at(y=-12, z=1), color='white')

    # Four paired peaks repeat the original roof's small gables.
    for i in range(8):
        angle = -90 if i % 2 == 0 else 90
        model.add('85984', pose=at(x=i-3.5, y=-12, z=1) @ spin(UP, angle), color='black')

    # The large pastry is the bakery's identifying sign.
    plaque = model.attach('15573', to=sign.open[0], by=('hole', 0),
                          orient=spin((1, 0, 0), 90), color='dark bluish grey')
    model.attach('33125', to=plaque.open[0], by=('hole', 0),
                 orient=spin((0, 0, 1), -90) @ spin((1, 0, 0), 90), color='dark orange')

    # Small green terrace with the original parasol.
    terrace = model.attach('3460', to=base.stud.near((-70, 0, -30)),
                           by=('hole', 0), orient=ID, color='green')
    pole = model.attach('64644', to=terrace.stud[1], by=('tube', 0), orient=ID, color='tan')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='dark tan')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
