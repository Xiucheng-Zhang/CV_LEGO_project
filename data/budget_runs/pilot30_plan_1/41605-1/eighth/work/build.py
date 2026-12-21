from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Thanos miniature')
    base = model.add('3958', color='black')
    torso = model.attach('3010py0', to=base.stud.near((-30, 0, 10)),
                         by=('hole', 0), orient=ID, color='dark blue')
    lower = model.attach('22885', to=torso.stud[1], by=('hole', 0),
                         orient=ID, color='light bluish grey')
    upper = model.attach('22885', to=lower.stud[1], by=('hole', 0),
                         orient=spin(UP, 180), color='light bluish grey')
    # Long dimension vertical; the two panels join the inner columns of the face.
    front_rot = spin((1, 0, 0), 90) @ spin(UP, 90)
    left = model.attach('3020', to=lower.open[0], by=('hole', 2),
                        orient=front_rot, color='medium lavender')
    right = model.attach('3020', to=lower.open[1], by=('hole', 3),
                         orient=front_rot, color='medium lavender')
    # Connector positions make the eye and chin placement independent of panel numbering.
    for panel, x in [(left, -30), (right, 30)]:
        model.attach('98138pz0', to=panel.stud.near((x, -54, -8)),
                     by=('tube', 0), orient=spin((1, 0, 0), 90), color='black')
    model.attach('2431pzi', to=left.stud.near((-30, -34, -8)),
                 by=('hole', 0), orient=spin((1, 0, 0), 90), color='medium lavender')
    model.attach('87079', to=left.stud.near((-30, -74, -8)),
                 by=('hole', 0), orient=spin((1, 0, 0), 90),
                 color='medium lavender')
    model.attach('87079', to=upper.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), -90) @ spin(UP, 90), color='medium lavender')
    cuff = model.attach('3023b', to=base.stud.near((30, 0, -10)),
                        by=('hole', 0), orient=ID, color='medium lavender')
    wrist = model.attach('99780', to=cuff.stud[0],
                         by=('hole', 0), orient=ID, color='black')
    model.attach('3069bpzj', to=wrist.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90), color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
