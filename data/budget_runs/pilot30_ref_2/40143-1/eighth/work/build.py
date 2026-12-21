"""A 26-piece miniature of the Bricktober bakery."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Miniature bakery')
    base = model.add('3035', color='black')

    # The shop's green masonry and projecting croissant sign.
    walls = []
    for x, z in [(-60, 10), (60, 10), (0, 30)]:
        walls.append(model.attach('98283', to=base.stud.near((x-10, 0, z)),
                                  by=('hole', 0), orient=ID, color='sand green'))
    model.attach('3065', to=base.stud.near((-10, 0, 10)),
                 by=('hole', 0), orient=ID, color='trans clear')

    # Continuous white floors replace the many small trim and window plates.
    floor = model.attach('3034', to=walls[0].stud[0], by=('hole', 0),
                         orient=ID, color='white')
    for level in range(2):
        columns = []
        for x, z in [(-60, 10), (0, 10), (60, 10), (-60, 30), (60, 30)]:
            stem, shade = ('11211', 'tan') if level == 0 and x == 0 else ('4216', 'sand blue')
            columns.append(model.attach(stem, to=floor.stud.near((x-10, -32-32*level, z)),
                                        by=('hole', 0), orient=ID, color=shade))
            if stem == '11211':
                sign = columns[-1]
        if level == 0:
            floor = model.attach('3034', to=columns[0].stud[0], by=('hole', 0),
                                 orient=ID, color='white')

    plaque = model.attach('15573', to=sign.open[0], by=('hole', 0),
                          orient=spin((1, 0, 0), 90), color='dark bluish grey')
    model.attach('33125', to=plaque.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color='dark orange')

    cornice = model.attach('4510', to=columns[0].stud[0], by=('hole', 0),
                           orient=ID, color='white')
    roof = model.attach('3035', to=cornice.stud[0], by=('hole', 1),
                        orient=ID, color='black')
    for x in (-40, 40):
        model.attach('85984', to=roof.stud.near((x-10, -104, 10)),
                     by=('hole', 0), orient=ID, color='black')

    # A strip of planting and the café parasol retain the street frontage.
    lawn = model.attach('3460', to=base.stud.near((-70, 0, -30)),
                        by=('hole', 0), orient=ID, color='green')
    pole = model.attach('64644', to=lawn.stud[1], by=('tube', 0),
                        orient=ID, color='tan')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='dark tan')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
