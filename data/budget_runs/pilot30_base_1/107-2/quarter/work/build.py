"""Reduced Canada Post tractor and box trailer, using original stock."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Reduced mail truck')
    along = spin(UP, 90)
    # The printed support brick ties the two chassis plates together.
    model.add('3034', pose=move(0, 0, -10) @ along, color='black')
    model.add('3034', pose=move(0, 0, 150) @ along, color='black')
    model.add('3032', pose=move(0, -32, -30) @ along, color='red')
    model.add('3029', pose=move(0, -32, 150) @ along, color='white')

    for z in (-70, 210):
        axle = model.add('4600', pose=move(0, 8, z), color='light grey')
        for i in range(2):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            model.add('4084', pose=rim.pose, color='black')

    # Raise the body above the tyres; large bricks minimize wall part count.
    model.add('3010', pose=move(0, -24, 0), color='red')
    model.add('3001p0d', pose=move(0, -24, 70) @ along, color='white')
    for x in (-30, 30):
        for y in (-56, -80, -104):
            model.add('3008', pose=move(x, y, 170) @ along, color='white')
    rear = model.add('3853', pose=move(0, -104, 260) @ spin(UP, 180), color='white')
    for hinge, yaw in ((0, 90), (5, -90)):
        model.attach('3856', to=rear.hinge[hinge], by=('hinge', 0), yaw=yaw, color='white')
    model.add('3032', pose=move(0, -112, 130) @ along, color='white')
    model.add('3031', pose=move(0, -112, 230), color='white')

    hood = model.add('3002', pose=move(0, -56, -60) @ along, color='red')
    model.attach('3021', to=hood.stud[0], by=('hole', 0), orient=along, color='blue')
    model.add('4175', pose=move(0, -72, -80), color='light grey')
    windshield = model.add('3823', pose=move(0, -112, -40), color='trans clear')
    model.attach('4213', to=windshield.open[0], by=('hole', 0), orient=ID, color='white')
    model.add('3821', pose=move(-30, -56, -20), color='red')
    model.add('3822', pose=move(30, -56, -20), color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
