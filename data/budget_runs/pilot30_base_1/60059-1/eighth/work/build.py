from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_logging_truck')
    chassis = model.add('2465', color='black', pose=move(-10,0,0) @ spin(UP,90))
    model.add('2465', color='black', pose=move(10,0,0) @ spin(UP,90))
    # Four wheels on the original individual wheel-pin plates.
    for z in (-120,100):
        for side in (-1,1):
            mount = model.add('4488', color='black', pose=move(side*20,24,z) @ spin(UP,0 if side==1 else 180))
            rim = model.attach('6014a', to=mount.hinge[0], by=('hinge',0), color='light bluish grey')
            model.attach('87697', to=rim.fixed[0], by=('fixed',0), color='rubber black')
    # Broad green cab floor, clear windshield, and original curved roof.
    front = model.attach('3032', to=chassis.stud.near((-10,0,-130)), by=('hole',9), orient=ID, color='green')
    screen = model.attach('4176', to=front.stud[8], by=('hole',3), orient=ID, color='trans clear')
    roof = model.attach('52031', to=screen.open[2], by=('hole',8), orient=ID, color='green')
    # A yellow bar supports the locking hinge and two-section crane boom.
    pedestal = model.attach('3941', to=chassis.stud.near((-10,0,70)), by=('hole',0), orient=ID, color='yellow')
    shaft = model.attach('30374', to=pedestal.cross[0], by=('bar',0), orient=ID, slide=30, color='yellow')
    pivot = model.attach('30552', to=shaft.bar[0], by=('cross',0), orient=spin((1,0,0),-90), slide=30, color='black')
    lower = model.attach('30387', to=pivot.hinge[0], by=('hinge',1), orient=spin(UP,-90) @ spin((0,0,1),-45), color='yellow')
    upper = model.attach('30387', to=lower.hinge[0], by=('hinge',1), orient=spin(UP,-90), color='yellow')
    model.attach('30396', to=upper.hinge[0], by=('hinge',0), orient=spin((1,0,0),-90), color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
