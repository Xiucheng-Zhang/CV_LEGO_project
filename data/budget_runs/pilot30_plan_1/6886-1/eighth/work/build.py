from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Reduced Galactic Peace Keeper')
    spine = model.add('3034', color='blue', pose=spin(UP, 90))
    beam = model.attach('3460', to=spine.stud.near((10, 0, 50)), by=('hole', 4), orient=ID, color='black')
    core = model.attach('3001', to=beam.stud[2], by=('hole', 0), orient=ID, color='black')
    riser = model.attach('3004', to=core.stud[2], by=('hole', 0), orient=ID, color='blue')
    roof = model.attach('4315', to=riser.stud[0], by=('hole', 1), orient=ID, color='blue')
    model.attach('2507', to=roof.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    model.attach('4857', to=core.stud[3], by=('hole', 9), orient=ID, color='blue')
    left = model.attach('4070', to=beam.stud[1], by=('hole', 1), orient=ID, color='blue')
    right = model.attach('4070', to=beam.stud[6], by=('hole', 1), orient=ID, color='blue')
    # Native panel length (+Y) points aft (+Z), with the printed faces out.
    model.attach('2468p53', to=left.open[0], by=('hole', 0), orient=spin((0,0,1),180) @ spin((1,0,0),90), color='black')
    model.attach('2468p54', to=right.open[0], by=('hole', 0), orient=spin((0,0,1),-90) @ spin((1,0,0),90), color='black')
    for stud, rot, pod_stud in [(0, 180, 4), (7, 90, 1)]:
        wing = model.attach('2450', to=beam.hole[stud], by=('stud', 2), orient=spin(UP, rot), color='blue')
        model.attach('4589', to=wing.stud[pod_stud], by=('tube', 0), orient=ID, color='trans red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
