from brickagent import Assembly, ID, UP, at, move, spin


def build():
    model = Assembly('Thanos reduced')
    base = model.add('3958', color='black')
    feet = []
    for x in (-30, 30):
        feet.append(model.attach('3024', to=base.stud.near((x, 0, -10)),
                                 by=('hole', 0), orient=ID, color='pearl gold'))
    lower = model.attach('3010', to=feet[0].stud[0], by=('hole', 0), orient=ID, color='dark blue')
    middle = model.attach('3010', to=lower.stud[0], by=('hole', 0), orient=ID, color='dark blue')
    chest = model.attach('3010py0', to=middle.stud[0], by=('hole', 0), orient=ID, color='dark blue')
    cap = model.attach('3020', to=chest.stud[0], by=('hole', 0), orient=ID, color='black')
    front_lower = model.attach('22885', to=cap.stud.near((-10, -88, -10)), by=('hole', 0), orient=ID, color='light bluish grey')
    front_upper = model.attach('22885', to=front_lower.stud[0], by=('hole', 0), orient=ID, color='light bluish grey')
    roof = model.attach('3020', to=front_upper.stud[0], by=('hole', 2), orient=ID, color='medium lavender')
    # The roof ties together the otherwise hollow, shallow head.
    model.attach('22885', to=roof.hole[5], by=('stud', 0), orient=spin(UP, 180), color='light bluish grey')
    model.attach('22885', to=roof.hole[6], by=('stud', 0), orient=spin(UP, 90), color='light bluish grey')
    model.attach('22885', to=roof.hole[1], by=('stud', 0), orient=spin(UP, -90), color='light bluish grey')
    facing = spin((1, 0, 0), 90)
    face = model.attach('92593', to=front_lower.open[0], by=('hole', 1), orient=facing, color='medium lavender')
    model.attach('87079', to=front_upper.open[0], by=('hole', 3), orient=facing, color='medium lavender')
    for x in (-30, 30):
        model.attach('98138pz0', to=face.stud.near((x, -118, -28)), by=('tube', 0), orient=facing, color='black')
    model.attach('2431pzi', to=front_lower.open.near((-10, -98, -20)), by=('hole', 1), orient=facing, color='medium lavender')
    # Large panels hang from the upper side studs and enclose the empty head.
    side_panels = {}
    for side in (-1, 1):
        side_panels[side] = model.add('3020', pose=move(side*48, -128, 0) @ spin((0,0,1), side*90), color='medium lavender')
    rear = spin((0,0,1), 90) @ spin((1,0,0), -90)
    for x in (-20, 20):
        model.add('87079', pose=move(x, -128, 28) @ rear, color='medium lavender')
    for side in (-1, 1):
        orient = spin((0,0,1), side*90) @ spin(UP, -side*90)
        shoulder = model.attach('3937', to=side_panels[side].stud.near((side*48, -98, side*10)),
                                by=('hole', 0), orient=orient, color='black')
        arm = model.attach('6134', to=shoulder.hinge[0], by=('hinge', 0),
                           orient=orient @ spin((1,0,0), 30), color='medium lavender')
        if side == 1:
            model.attach('3069bpzj', to=arm.open[1], by=('hole', 0),
                         orient=orient @ spin((1,0,0), 30), color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
