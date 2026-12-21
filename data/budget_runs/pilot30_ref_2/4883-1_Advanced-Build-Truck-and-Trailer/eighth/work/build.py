"""A 26-piece truck and low trailer, using the original set's inventory."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly('truck_and_trailer')
    quarter = spin(UP, 90)
    # The narrow centre plate connects the tractor and trailer decks.
    model.add('3035', pose=move(0, 0, 40) @ quarter, color='black')
    model.add('2445', pose=move(0, -8, 220) @ quarter, color='black')
    model.add('3029', pose=move(0, 0, 300) @ quarter, color='black')

    # Three complete wheel pairs; all six tyres touch the same ground plane.
    for z in (0, 100, 360):
        axle = model.add('6249', pose=move(0, 8, z), color='dark bluish grey')
        for side in range(2):
            rim = model.attach('51377', to=axle.pin[side], by=('socket', 0),
                               orient=spin(UP, -90 if side == 0 else 90),
                               color='metallic silver')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')

    # Six-stud-wide cab with the original windscreen and a curved red roof.
    for z in (-30, 30):
        model.add('3010', pose=move(0, -24, z), color='red')
    model.add('3032', pose=move(0, -32, 0), color='red')
    model.add('4176', pose=move(0, -80, -10), color='trans brown')
    bracket = model.add('2436a', pose=move(0, -40, 30) @ spin(UP, 180), color='red')
    model.attach('3032', to=bracket.open[0], by=('hole', 19),
                 orient=spin((1, 0, 0), -90), color='red')
    model.add('45677', pose=move(0, -96, 30), color='red')
    model.add('3032', pose=move(0, -16, 220), color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
