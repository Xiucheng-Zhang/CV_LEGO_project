from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Easter sheep')
    base = model.add('3958', color='black')
    feet = []
    for x in (-10, 10):
        feet.append(model.attach('3004', to=base.stud.near((x, 0, -10)),
                                 by=('hole', 0), orient=spin(UP, 90),
                                 color='light bluish grey'))
    front = back = None
    for level in range(3):
        for rear in (False, True):
            previous = back if rear else front
            target = (feet[0].stud.near((-10, -24, 10 if rear else -10))
                      if previous is None else previous.stud[0])
            part = model.attach('22885', to=target, by=('hole', 2 if rear and previous is None else 0),
                                orient=spin(UP, 180) if rear else ID, color='white')
            if rear:
                back = part
            else:
                front = part
                if level == 0:
                    torso = model.attach('3031', to=front.open[0], by=('hole', 5),
                                         orient=spin((1, 0, 0), 90), color='white')
    # Forward facing plates: local X is vertical for the 2x3 face halves.
    face_orientation = spin((1, 0, 0), 90) @ spin(UP, 90)
    faces = []
    for connector_index, face_hole in ((0, 2), (1, 3)):
        faces.append(model.attach('3021', to=front.open[connector_index],
                                  by=('hole', face_hole), orient=face_orientation,
                                  color='light bluish grey'))
    model.attach('3031', to=back.open[0], by=('hole', 9),
                 orient=spin((1, 0, 0), -90), color='white')
    for side, face in zip((-1, 1), faces):
        model.attach('98138pz1', to=face.stud.near((side * 30, -114, -28)),
                     by=('tube', 0), orient=spin((1, 0, 0), 90), color='black')
        model.attach('11477', to=face.stud.near((side * 30, -154, -28)),
                     by=('hole', 1), orient=spin((1, 0, 0), 90) @ spin(UP, 180),
                     color='light bluish grey')
    model.attach('85984', to=faces[0].stud.near((-10, -114, -28)),
                 by=('hole', 1), orient=spin((1, 0, 0), 90) @ spin(UP, 180),
                 color='light bluish grey')
    model.attach('49307', to=faces[0].stud.near((-10, -154, -28)),
                 by=('hole', 0), orient=spin((1, 0, 0), 90), color='white')
    grass = model.attach('30565', to=base.stud.near((50, 0, -30)), by=('hole', 0),
                         orient=ID, color='lime')
    for point, lower_color, upper_color in [((70, -8, -10), 'red', 'dark turquoise'),
                                           ((90, -8, 30), 'yellow', 'medium azure')]:
        lower = model.attach('24947', to=grass.stud.near(point), by=('tube', 0),
                             orient=ID, color=lower_color)
        model.attach('30367b', to=lower.open[0], by=('hole', 0), orient=ID, color=upper_color)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
