"""A compact, 34-piece version of the red and white mail truck."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('reduced_mail_truck')
    along = spin(UP, 90)

    # Two chassis beams link the cab and trailer and provide wheel clearance.
    model.add('3008', color='white', pose=move(10, -32, -10) @ along)
    model.add('3008', color='white', pose=move(10, -32, 210) @ along)
    model.add('3032', color='red', pose=move(0, -40, -10) @ along)
    model.add('3029', color='white', pose=move(0, -40, 170) @ along)

    # Keep full tyre and hub assemblies at either end of the truck.
    for z in (-70, 230):
        axle = model.add('4600', color='light grey', pose=move(0, -8, z))
        for side in range(2):
            hub = model.attach('4624', to=axle.hinge[side], by=('hinge', 0), color='light grey')
            model.add('4084', pose=hub.pose, color='black')

    # The original windscreen, hinged roof and radiator define the tractor.
    model.add('3002', color='red', pose=move(0, -64, -60) @ along)
    model.add('4175', color='light grey', pose=move(0, -72, -80))
    for z in (-20, 40):
        model.add('3010', color='red', pose=move(0, -64, z))
    model.add('3823', color='trans clear', pose=move(0, -112, -20))
    rear = model.add('4214', color='white', pose=move(0, -112, 40))
    model.attach('4213', to=rear.hinge[0], by=('hinge', 0), orient=ID, color='white')

    # Staggered white brick courses give the long box a rigid shell.
    for x in (-30, 30):
        for y in (-64, -88):
            for z in (110, 230):
                model.add('3009', color='white', pose=move(x, y, z) @ along)
        model.add('3008', color='white', pose=move(x, -112, 130) @ along)
        model.add('3010', color='white', pose=move(x, -112, 250) @ along)
    model.add('3029', color='white', pose=move(0, -120, 170) @ along)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
