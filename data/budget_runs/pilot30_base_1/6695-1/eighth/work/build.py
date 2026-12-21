"""A compact thirteen-piece interpretation of the original Shell tanker."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact Shell tanker')
    chassis = model.add('3832', pose=spin(UP, 90), color='black')
    for z in (-40, 80):
        model.attach('122c01', to=chassis.hole.near((-10, 8, z-10)),
                     by=('stud', 0), orient=ID, color='black')
        # The offset-tread tires seat slightly off the nominal library frames.
        for x in (-32, 30):
            model.add('4084', pose=move(x, 14, z) @ spin(UP, 90), color='black')
    glass = model.attach('3823', to=chassis.stud.near((-10, 0, -90)),
                         by=('hole', 2), orient=ID, color='trans clear')
    model.attach('4213', to=glass.open[0], by=('hole', 0),
                 orient=ID, color='white')
    sill = model.attach('3020', to=chassis.stud.near((10, 0, 30)),
                        by=('hole', 0), orient=spin(UP, 90), color='yellow')
    body = model.attach('3001', to=sill.stud.near((10, -8, 30)),
                        by=('hole', 0), orient=spin(UP, 90), color='white')
    model.attach('3037', to=body.stud.near((10, -32, 50)),
                 by=('hole', 3), orient=spin(UP, 90), color='white')
    model.attach('3037', to=body.stud.near((-10, -32, 70)),
                 by=('hole', 3), orient=spin(UP, -90), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
