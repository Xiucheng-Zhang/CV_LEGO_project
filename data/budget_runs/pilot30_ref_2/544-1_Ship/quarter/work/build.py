"""A compact cargo ship retaining the striped hull, mast and wheelhouse."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Ship')
    # Stagger the yellow keel and red deck seams to tie the long hull together.
    for x in (-160, -80, 0, 80, 160):
        model.add('3001', color='yellow', pose=move(x, 0, 0))
    for z in (-10, 10):
        model.add('3008', color='red', pose=move(-140, -24, z))
        model.add('3009', color='red', pose=move(0, -24, z))
    for x in (100, 180):
        model.add('3001', color='red', pose=move(x, -24, 0))

    bow = model.add('3001', color='blue', pose=move(-180, -48, 0))
    fitting = model.attach('3137c05', color='black', to=bow.stud[4],
                           by=('hole', 0), orient=spin(UP, 90))
    # The crossbar and its red tips preserve the distinctive signal mast.
    mast = model.attach('3004', color='yellow', to=fitting.stud[1],
                        by=('hole', 0), orient=spin(UP, 90))
    for _ in range(2):
        mast = model.attach('3004', color='yellow', to=mast.stud[0],
                            by=('hole', 0), orient=spin(UP, 90))
    cross = model.attach('3010', color='yellow', to=mast.stud[0],
                         by=('hole', 1), orient=spin(UP, 90))
    tip = model.attach('3004', color='yellow', to=cross.stud[1],
                       by=('hole', 0), orient=spin(UP, 90))
    model.attach('3004', color='yellow', to=tip.stud[0],
                 by=('hole', 0), orient=spin(UP, 90))
    for i in (0, 3):
        model.attach('3005', color='red', to=cross.stud[i],
                     by=('hole', 0), orient=ID)

    # Solid white accommodation block, red wheelhouse and glazed bridge.
    for y in (-48, -72):
        model.add('3001', color='white', pose=move(160, y, 0))
    model.add('3001', color='red', pose=move(160, -96, 0))
    for x in (130, 190):
        model.add('3004', color='trans clear',
                  pose=move(x, -120, 0) @ spin(UP, 90))
    model.add('3020', color='red', pose=move(160, -128, 0))
    model.add('3299', color='red', pose=move(-20, -48, 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
