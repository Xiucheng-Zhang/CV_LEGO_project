"""A 25-piece six-wheel version of the LEGOLAND truck."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced LEGOLAND truck')
    # Two continuous rails tie all three axles and the cab together.
    for x in (-10, 10):
        model.add('2465', color='light grey', pose=move(x, 0, 0) @ spin(UP, 90))
    for z in (-140, 80, 140):
        axle = model.add('6157', color='black', pose=move(0, 16, z))
        for i in (0, 1):
            rim = model.attach('6014a', to=axle.hinge[i], by=('hinge', 0), color='white')
            model.attach('6015', to=rim.fixed[0], by=('fixed', 0), color='black')

    floor = model.add('3031', color='black', pose=move(0, -8, -20))
    for stem, x in (('3188', -30), ('3189', 30)):
        model.attach(stem, to=floor.stud.near((x, -8, -50)), by=('hole', 0), orient=ID, color='red')
    model.attach('4215b', to=floor.stud.near((-30, -8, 10)), by=('hole', 0), orient=ID, color='black')
    model.add('3010', color='red', pose=move(0, -24, -110))
    hood = model.add('4858', color='black', pose=move(0, -48, -110))
    wind = model.attach('2437', to=hood.stud[0], by=('hole', 0), orient=ID, color='trans light blue')
    # A single long roof spans the windshield and the rear wall.
    model.add('3032', color='black', pose=move(0, -88, -40) @ spin(UP, 90))
    scene = Assembly('Truck')
    scene.add(model, pose=spin(UP, -60))
    return scene


if __name__ == '__main__':
    from brickagent import check
    check(build())
