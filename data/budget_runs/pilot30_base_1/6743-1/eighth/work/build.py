"""Compact 21-piece interpretation of the green Street Speeder."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Street Speeder compact')
    quarter = spin(UP, 90)
    base = model.add('3036', color='light bluish grey', pose=quarter)
    # Two continuous green sills form the body over the chassis.
    rails = []
    for x in (-40, 40):
        rails.append(model.add('3034', color='green', pose=move(x, -8, 0) @ quarter))
    # Wheel holders seat against the underside of the chassis.
    for x in (-50, 50):
        for z in (-60, 60):
            orientation = spin(UP, 90 if x > 0 else -90)
            holder = model.add('2458', color='light bluish grey', pose=move(x, 8, z) @ orientation)
            rim = model.attach('55981', to=holder.pin[0], by=('socket', 0), orient=orientation @ spin(UP, 180), slide=9, color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    glass = model.attach('58181', to=rails[0].stud.near((-50, -8, -10)), by=('hole', 0), orient=ID, color='trans clear')
    roof = model.attach('3032', to=glass.stud[0], by=('hole', 0), orient=ID, color='green')
    for x in (-30, 30):
        model.add('2431', color='white', pose=move(x, -48, 60) @ quarter)
    for x in (-30, 30):
        model.attach('50950', to=rails[0 if x < 0 else 1].stud.near((x, -8, -70)), by=('hole', 1), orient=ID, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
