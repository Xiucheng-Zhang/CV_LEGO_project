"""Fifteen-piece Space Police patrol craft, using only the original inventory."""
from brickagent import Assembly, ID, UP, Pose, spin


def build():
    model = Assembly('Galactic Peace Keeper — 15 pieces')
    floor = model.add('3034', pose=spin(UP, 90), color='blue')

    # Inverted slopes replace the layered chassis.
    front = model.attach('3747a', to=floor.stud.near((-10, 0, -50)),
                         by=('hole', 0), orient=ID, color='blue')
    model.attach('4856', to=front.open.near((10, -24, -90)),
                 by=('hole', 0), orient=spin(UP, 180), color='black')
    rear = model.attach('4854', to=floor.stud.near((10, 0, 30)),
                        by=('hole', 0), orient=spin(UP, 90), color='blue')

    # Printed panels form the rear compartment and support the canopy hinge.
    walls = []
    for side in (-1, 1):
        walls.append(model.attach('2362ap53' if side == -1 else '2362ap54',
                     to=rear.open.near((side*30, -24, 30)),
                     by=('hole', 1 if side == -1 else 0),
                     orient=spin(UP, side*90), color='black'))
    roof = model.attach('4315', to=walls[0].stud.near((-30, -96, 30)),
                        by=('hole', 0), orient=ID, color='blue')
    model.attach('2507', to=roof.hinge[0], by=('hinge', 0), orient=ID, color='trans red')

    # A single transverse plate carries both fairings and both small wings.
    beam = model.attach('3460', to=rear.open.near((-30, -24, 90)),
                        by=('hole', 2), orient=ID, color='black')
    for side in (-1, 1):
        head = model.attach('4070', to=beam.stud.near((side*70, -32, 90)),
                            by=('hole', 1), orient=ID, color='blue')
        panel_rotation = ((-1,0,0, 0,0,1, 0,1,0) if side == -1 else
                          (0,0,-1, -1,0,0, 0,1,0))
        model.attach('2468p53' if side == -1 else '2468p54',
                     to=head.open[0], by=('hole', 0),
                     orient=Pose(rot=panel_rotation), color='black')
        model.attach('2450', to=beam.hole[7 if side == 1 else 0],
                     by=('stud', 2), orient=ID if side == 1 else spin(UP, -90),
                     color='blue')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
