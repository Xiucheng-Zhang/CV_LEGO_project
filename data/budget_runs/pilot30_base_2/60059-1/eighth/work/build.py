from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Compact logging truck')
    along = spin(UP, 90)
    rails = [model.add('2465', pose=move(x, 0, 0) @ along, color='black') for x in (-10, 10)]
    for side, rail in zip((-1, 1), rails):
        for z in (-110, 110):
            mount = model.attach('4488', to=rail.hole.near((side*10,24,z-10)), by=('stud', 0 if side==1 else 1), orient=ID if side==1 else spin(UP,180), color='black')
            rim = model.attach('6014a', to=mount.hinge[0], by=('hinge',0), color='light bluish grey')
            model.attach('87697', to=rim.fixed[0], by=('fixed',0), color='rubber black')
    floor = model.attach('87609', to=rails[0].stud.near((-10,0,-130)), by=('hole',4), orient=ID, color='green')
    glass = model.attach('4176', to=floor.stud[1], by=('hole',3), orient=ID, color='trans clear')
    model.attach('52031', to=glass.open[2], by=('hole',8), orient=ID, color='green')
    pedestal = model.attach('3941', to=rails[0].stud.near((-10,0,130)), by=('hole',0), orient=ID, color='yellow')
    shaft = model.attach('30374', to=pedestal.cross[0], by=('bar',0), slide=30, orient=ID, color='yellow')
    pivot = model.attach('30552', to=shaft.bar[0], by=('cross',0), slide=30, orient=spin((1,0,0),-90), color='black')
    boom = model.attach('30387', to=pivot.hinge[0], by=('hinge',1), orient=spin((1,0,0),-45) @ spin(UP,-90), color='yellow')
    fore = model.attach('30387', to=boom.hinge[0], by=('hinge',1), orient=spin(UP,-90), color='yellow')
    model.attach('30396', to=fore.hinge[0], by=('hinge',0), orient=spin((1,0,0),-90), color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
