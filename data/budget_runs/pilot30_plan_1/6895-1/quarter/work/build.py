"""A compact Space Police rover using the original model's inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Space Police compact rover')
    # Axles remain level; the broad plates brace both wheel mounts.
    front = model.add('3032', color='black', pose=move(0, 0, -100))
    rear = model.add('3032', color='blue', pose=move(0, 0, 100))
    spine = model.attach('3034', color='black', to=front.stud.near((10, 0, -70)),
                         by=('hole', 0), orient=spin(UP, 90))
    for deck, z in ((front, -100), (rear, 100)):
        for side in (-1, 1):
            orient = ID if side == 1 else spin(UP, 180)
            mount = model.attach('2444', color='black' if z < 0 else 'blue',
                to=deck.stud.near((side * 50, 0, z - side * 10)),
                by=('hole', 0), orient=orient)
            pin = model.attach('3673', color='light grey', to=mount.socket[0],
                by=('pin', 0), orient=ID if side == 1 else spin(UP, 180), slide=0)
            model.attach('2515a', color='black', to=pin.pin[1],
                by=('socket', 0), orient=spin(UP, 90 * side), slide=0)

    bulkhead = model.attach('3001', color='blue', to=spine.stud.near((-10, -8, -50)),
                            by=('hole', 3), orient=ID)
    shoulder = model.attach('3037', color='blue', to=bulkhead.stud[7],
                            by=('hole', 0), orient=spin(UP, 180))
    hinge = model.attach('4315', color='black', to=shoulder.stud[3],
                         by=('hole', 0), orient=ID)
    model.attach('2507', color='trans red', to=hinge.hinge[0],
                 by=('hinge', 0), orient=ID)
    floor = model.attach('4732', color='black', to=front.stud.near((-10, 0, -110)),
                         by=('hole', 2), orient=ID)
    nose = model.attach('3020', color='black', to=floor.hole[0],
                        by=('stud', 3), orient=ID)

    # The pod is built along the vehicle's length, keeping the text horizontal.
    pedestal = model.attach('3700', color='black', to=spine.stud.near((-10, -8, 50)),
                            by=('hole', 2), orient=ID)
    pod_mount = model.attach('4625', color='blue', to=pedestal.open[0],
                             by=('hole', 1), orient=ID)
    pod_orientation = spin((1, 0, 0), 90) @ spin(UP, 180)
    pod_front = model.attach('4857', color='blue', to=pod_mount.hinge[0],
                             by=('hinge', 0), orient=pod_orientation)
    end_bricks = []
    for stem, side in (('2362ap53', -1), ('2362ap54', 1)):
        panel_orientation = pod_orientation @ spin(UP, 90 * side)
        sign = model.attach(stem, color='black',
            to=pod_front.hole[7 if side == -1 else 0],
            by=('stud', 0), orient=panel_orientation)
        end_bricks.append(model.attach('3004', color='blue', to=sign.hole[0],
                                       by=('stud', 0), orient=panel_orientation))
    pod_rear = model.attach('4854', color='blue', to=end_bricks[1].hole[0],
                            by=('stud', 0), orient=pod_orientation)
    # Two raised red rails preserve the roof detail without striking the end cap.
    for i in (0, 6):
        clip = model.attach('4085b', color='blue', to=pod_rear.open[i],
                            by=('hole', 0), orient=pod_orientation)
        model.attach('3957a', color='trans red', to=clip.clip[0],
                     by=('bar', 0), orient=pod_orientation, slide=36)

    for side in (-1, 1):
        model.attach('3298p53', color='black', to=spine.stud.near((side * 10, -8, -10 * side)),
                     by=('hole', 2), orient=spin(UP, 90 * side))
    return model


if __name__ == '__main__':
    from brickagent import check
    rover = build()
    check(rover)
    rover.write('model.mpd')
