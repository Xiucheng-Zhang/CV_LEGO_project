from brickagent import Assembly, ID, UP, Pose, spin


def build():
    m = Assembly('Galactic Peace Keeper compact')
    base = m.add('3034', color='blue', pose=spin(UP, 90))
    nose = m.attach('4856', to=base.stud.near((10, 0, -70)), by=('hole', 0), orient=spin(UP, 180), color='black')
    rear = m.attach('4854', to=base.stud.near((-10, 0, 70)), by=('hole', 2), orient=ID, color='blue')
    # The canopy is supported by a short, solid central pillar.
    pillar = m.attach('3001', to=rear.open.near((-30, -24, 50)), by=('hole', 1), orient=ID, color='black')
    top = m.attach('3004', to=pillar.stud.near((-10, -48, 30)), by=('hole', 0), orient=ID, color='blue')
    roof = m.attach('4315', to=top.stud[0], by=('hole', 1), orient=ID, color='blue')
    m.attach('2507', to=roof.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    cross = m.attach('3460', to=rear.stud.near((-30, -8, 90)), by=('hole', 2), orient=ID, color='black')
    for x, part, rot in [
        (-50, '2468p53', (-1,0,0, 0,0,1, 0,1,0)),
        (50, '2468p54', (0,0,-1, -1,0,0, 0,1,0)),
    ]:
        mount = m.attach('4070', to=cross.stud.near((x, -32, 100)), by=('hole', 1), orient=ID, color='blue')
        m.attach(part, to=mount.open[0], by=('hole', 0), orient=Pose(rot=rot), color='black')
    window = m.attach('4033', to=cross.stud[2], by=('hole', 0), orient=ID, color='blue')
    m.attach('3855b', to=window.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    m.attach('3039p23', to=pillar.stud.near((-10, -48, 50)), by=('hole', 0), orient=ID, color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png')
