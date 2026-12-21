"""A compact, seventeen-piece red and white mail truck."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('mail_truck')
    chassis = model.add('3034', pose=move(0, 0, 40) @ spin(UP, 90), color='black')
    for z in (-20, 100):
        axle = model.attach('4600', to=chassis.hole.near((-10, 8, z-10)), by=('stud', 0), orient=ID, color='light grey')
        for i in (0, 1):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            # These offset-tread tyres seat concentrically on the small rims.
            model.add('4084', pose=rim.pose, color='black')
    cab = model.attach('3002', to=chassis.stud.near((10, 0, -30)), by=('hole', 0), orient=spin(UP, 90), color='red')
    model.attach('3823', to=cab.stud.near((-10, -24, -30)), by=('hole', 2), orient=ID, color='trans clear')
    for side in (-1, 1):
        holder = model.attach('4070', to=cab.stud.near((side*10, -24, 10)), by=('hole', 1), orient=spin(UP, side*90), color='black')
        orient = spin((0, 0, 1), side*90) @ spin(UP, 90)
        model.attach('3029', to=holder.open[0], by=('hole', 0 if side==1 else 3), orient=orient, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
