"""A compact three-car Christmas train, built from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Christmas train')
    along = spin(UP, 90)
    # The white spine connects all three red car decks.
    spine = model.add('3034', color='white', pose=move(0, 8, 80) @ along)
    engine = model.add('3031', color='red')
    cargo = model.add('3020', color='red', pose=move(0, 0, 80))
    coach = model.add('3031', color='red', pose=move(0, 0, 160))
    for z in (20, 80, 140):
        axle = model.attach('4600', to=spine.hole.near((-10, 16, z-10)),
                            by=('stud', 0), orient=ID, color='black')
        for i in range(2):
            model.attach('93595', to=axle.hinge[i], by=('hinge', 0), color='black')
    # Glazed cab and passenger compartment.
    for z in (20, 160):
        for x in (-30, 30):
            model.add('60592c01', color='red', pose=move(x, -48, z) @ along)
        model.add('88930', color='dark green', pose=move(0, -48, z))
    # The engine's cylindrical boiler and gold front face.
    bracket = model.add('99207', color='black', pose=move(0, -8, 10))
    boiler_rot = spin((1, 0, 0), 90)
    boiler = model.add('6143', color='red', pose=move(0, -40, -28) @ boiler_rot)
    chimney_bracket = model.add('99780', color='red',
        pose=move(0, -50, -36) @ spin(UP, 180) @ spin((1, 0, 0), -90))
    chimney_base = model.add('15573', color='red', pose=move(0, -72, -38))
    model.attach('3062b', to=chimney_base.open[0], by=('tube', 0), orient=ID, color='red')
    face = model.add('18674', color='white', pose=move(0, -40, -44) @ boiler_rot)
    model.attach('4740', to=face.open[0], by=('tube', 0), orient=boiler_rot, color='pearl gold')
    model.add('6191', color='dark green', pose=move(0, -32, 90))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
