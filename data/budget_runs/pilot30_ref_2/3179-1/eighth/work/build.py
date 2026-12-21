from brickagent import Assembly, UP, spin


def build():
    model = Assembly('compact_repair_truck')
    across = spin(UP, 90)
    chassis = model.add('3029', color='light bluish grey', pose=across)

    # Four arches retain the original truck's wheelbase and width.
    arches = {}
    for x in (-40, 40):
        for z in (-80, 80):
            arches[x, z] = model.attach(
                '50745', color='dark bluish grey',
                to=chassis.stud.near((-30 if x < 0 else 30, 0, z - 10)),
                by=('hole', 1 if x < 0 else 0),
                orient=spin(UP, -90 if x < 0 else 90))

    # Yellow nose and transverse support for the rear cab pillars.
    rails = {}
    for z in (-110, -10):
        rails[z] = model.attach(
            '52501', color='yellow', to=chassis.stud.near((30, 0, z)),
            by=('hole', 0), orient=across)

    model.attach('4176', color='trans brown',
                 to=arches[-40, -80].stud.near((-50, -24, -90)),
                 by=('hole', 0), orient=spin(UP, 0))
    pillars = {}
    for x in (-50, 50):
        pillars[x] = model.attach(
            '3245a', color='yellow',
            to=rails[-10].open.near((x, -24, -10)),
            by=('hole', 1), orient=across)
    model.attach('52031', color='yellow',
                 to=pillars[-50].stud.near((-50, -72, -30)),
                 by=('hole', 5), orient=spin(UP, 0))

    # The long hinge brick doubles as the boom and its mounting structure.
    boom = model.attach(
        '30388', color='light bluish grey',
        to=arches[40, 80].stud.near((30, -24, 90)),
        by=('hole', 4), orient=across)
    model.attach('51858', color='white', to=boom.hinge[0],
                 by=('hinge', 0), orient=spin(UP, 180))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
