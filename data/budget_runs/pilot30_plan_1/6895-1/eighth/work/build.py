from brickagent import Assembly, ID, UP, spin, check


def build():
    model = Assembly('Space police rover')
    spine = model.add('3032', color='black', pose=spin(UP, 90))
    front = model.attach('3034', to=spine.stud.near((-10, 0, -50)),
                         by=('hole', 7), orient=ID, color='black')
    rear = model.attach('3032', to=spine.stud.near((-10, 0, 50)),
                        by=('hole', 8), orient=ID, color='blue')
    bases = [front, rear]
    for index, base in enumerate(bases):
        for side in [-1, 1]:
            orientation = spin(UP, 90 * side)
            # Mounts run fore/aft, with their pins directed outwards.
            target = base.hole.near((side * (70 if index == 0 else 50), 0, (-80 if index == 0 else 80) - 10))
            if index == 0:
                mount = model.attach('2458', to=target, by=('stud', 1 if side == -1 else 0),
                                     orient=orientation, color='black')
                axle = mount.pin[0]
            else:
                mount = model.attach('3700', to=target, by=('open', 1 if side == -1 else 0),
                                     orient=orientation, color='black')
                pin = model.attach('3673', to=mount.socket[0], by=('pin', 0),
                                   align=((1, 0, 0), (side, 0, 0)), slide=4, color='light grey')
                axle = pin.pin[1]
            model.attach('2515a', to=axle, by=('socket', 0),
                         orient=spin(UP, 90 * side), slide=(14 if index == 0 else -14), color='black')
    rear = bases[1]
    wall = model.attach('4033', to=rear.stud.near((-30, -8, 50)),
                        by=('hole', 0), orient=ID, color='blue')
    hinge = model.attach('4315', to=wall.open[0], by=('hole', 0), orient=ID, color='black')
    model.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    roof = model.attach('4857', to=hinge.stud[0], by=('hole', 8), orient=ID, color='blue')
    model.attach('2362ap53', to=rear.stud.near((-10, -8, 110)), by=('hole', 0),
                 orient=ID, color='black')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
