from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact red truck')
    # A narrow, deep chassis clears the raised wheel-pin shoulders.
    floor = model.add('2456', color='black', pose=spin(UP, 90))
    # Exposed original white rims retain four wheels within the piece budget.
    for z in (-40, 40):
        axle = model.attach('6157', to=floor.hole.near((-10, 24, z - 10)),
                            by=('stud', 0), orient=ID, color='black')
        for i in (0, 1):
            model.attach('6014a', to=axle.hinge[i], by=('hinge', 0), color='white')
    # Preserve the red doors, blue glazing, black hood, and enclosed cab.
    doors = []
    for stem, x in [('3188', -10), ('3189', 10)]:
        doors.append(model.attach(stem, to=floor.stud.near((x, 0, -30)),
                                  by=('hole', 0), orient=ID, color='red'))
    glass = model.attach('2437', to=doors[0].stud[0], by=('hole', 1),
                         orient=ID, color='trans light blue')
    roof = model.attach('3031', to=glass.open[0], by=('hole', 0), orient=ID, color='black')
    model.attach('4215b', to=roof.hole.near((-30, -80, 50)),
                 by=('open', 0), orient=ID, color='black')
    model.attach('4858', to=floor.stud.near((-10, 0, -50)),
                 by=('hole', 0), orient=ID, color='black')
    # Match the heading used in the reference's four camera views.
    result = Assembly('Red truck')
    result.add(model, pose=spin(UP, -60))
    return result


if __name__ == '__main__':
    from brickagent import check
    check(build())
