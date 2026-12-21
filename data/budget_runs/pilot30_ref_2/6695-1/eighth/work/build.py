from brickagent import Assembly, ID, UP, move, spin


def build():
    """A thirteen-piece tanker using only the original model's inventory."""
    model = Assembly('Compact Shell tanker')
    along = spin(UP, 90)
    chassis = model.add('3832', pose=move(0, 0, 40) @ along, color='black')

    # Complete wheel units retain the original three-axle layout.
    for z in (-40, 40, 120):
        model.attach('122c01', to=chassis.hole.near((-10, 8, z - 10)),
                     by=('stud', 0), orient=ID, color='black')

    cab = model.attach('4211', to=chassis.stud.near((-10, 0, -50)),
                       by=('hole', 4), orient=ID, color='red')
    glass = model.attach('3823', to=cab.stud[0], by=('hole', 1),
                         orient=ID, color='trans clear')
    model.attach('4213', to=glass.open[0], by=('hole', 0),
                 orient=ID, color='white')

    base = model.attach('3795', to=chassis.stud.near((-10, 0, 70)),
                        by=('hole', 1), orient=along, color='yellow')
    support = model.attach('3001', to=base.stud.near((10, -8, 90)),
                           by=('hole', 0), orient=along, color='white')

    # The longitudinal core ties together all four tank shoulders.
    for x, angle, holes in ((-10, -90, (1, 7)), (10, 90, (7, 1))):
        for z, hole in zip((110, 130), holes):
            model.attach('3037', to=support.stud.near((x, -32, z)),
                         by=('hole', hole), orient=spin(UP, angle), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check

    model = build()
    check(model)
    model.write('model.mpd')
