"""Reduced six-wheel forestry truck, using only the source inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Logging truck')
    turn = spin(UP, 90)
    # Two long rails carry all three axles.
    for x in (-10, 10):
        m.add('2465', color='black', pose=move(x, -24, -60) @ turn)
    for z in (-200, 0, 80):
        for side in (-1, 1):
            mount = m.add('4488', color='black', pose=move(side*20, 0, z) @ spin(UP, 0 if side == 1 else 180))
            rim = m.attach('6014a', to=mount.hinge[0], by=('hinge', 0), color='light bluish grey')
            m.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    # Compact cab, with the original full-width windscreen and curved roof.
    floor = m.add('3032', color='green', pose=move(0, -32, -220))
    nose = m.add('87609', color='green', pose=move(0, -48, -250))
    wind = m.attach('4176', to=nose.stud[0], by=('hole', 2), orient=ID, color='trans clear')
    for x in (-20, 20):
        m.add('87544', color='green', pose=move(x, -104, -190))
    m.add('52031', color='green', pose=move(0, -112, -190))
    # Cross bearers and four tall log stakes.
    for z in (-130, 10):
        bearer = m.add('3666', color='green', pose=move(0, -32, z))
        for x in (-50, 50):
            m.attach('87617', to=bearer.stud.near((x, -32, z)), by=('tube', 0), orient=spin(UP, 90 if x < 0 else -90), color='black')
    deck = m.add('3020', color='dark bluish grey', pose=move(0, -32, 80))
    cyl = m.attach('3941', to=deck.stud.near((-10,-32,70)), by=('hole',0), orient=ID, color='yellow')
    cyl = m.attach('3941', to=cyl.stud[0], by=('hole',0), orient=ID, color='yellow')
    axle = m.attach('32062', to=cyl.cross[0], by=('axle',0), orient=spin((0,0,1),90), slide=10, color='red')
    hub = m.attach('30552', to=axle.axle[0], by=('cross',0), orient=spin((1,0,0),-90), slide=18, color='black')
    # Boom rises from the rear, then reaches forward over the load bed.
    arm = m.attach('30387', to=hub.hinge[0], by=('hinge',1), orient=spin(UP,-90) @ spin((0,0,1),-45), color='yellow')
    arm = m.attach('30387', to=arm.hinge[0], by=('hinge',1), orient=spin(UP,-90), color='yellow')
    tip = m.attach('30396', to=arm.hinge[0], by=('hinge',0), orient=spin((1,0,0),-90), color='yellow')
    grip = m.attach('48336', to=tip.open[1], by=('post',0), orient=spin((1,0,0),90), color='black')
    for offset, angle in ((-10, 60),(10, 60)):
        m.attach('92220', to=grip.bar[0], by=('clip',0), slide=offset, orient=spin((1,0,0), angle), color='yellow')
    # The lower front and the operator seat retain the two main color accents.
    m.attach('87609', to=nose.open[0], by=('hole',8), orient=spin((1,0,0),90) @ spin(UP,180), color='green')
    platform = m.attach('32001', to=cyl.stud[0], by=('hole',4), orient=ID, color='black')
    m.attach('4079', to=platform.stud[0], by=('hole',0), orient=ID, color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
