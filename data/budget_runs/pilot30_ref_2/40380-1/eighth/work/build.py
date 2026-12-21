from brickagent import Assembly, ID, UP, spin


def build():
    m = Assembly('Easter sheep')
    base = m.add('3958', color='black')
    # Feet and the two tall white side walls.
    walls = []
    for x, angle in ((-30, -90), (30, 90)):
        foot = m.attach('3004', to=base.stud.near((x, 0, -10)),
                        by=('hole', 0), orient=spin(UP, 90), color='light bluish grey')
        # The long axes of the feet and walls follow the depth of the sheep.
        wall = foot
        for _ in range(3):
            wall = m.attach('22885', to=wall.stud.near((x, wall.stud[0].at[1], -10)),
                            by=('hole', 0 if angle == 90 else 2),
                            orient=spin(UP, angle), color='white')
        walls.append(wall)
    cap = m.attach('3031', to=walls[0].stud.near((-30, -144, -10)),
                   by=('hole', 1), orient=ID, color='white')
    m.attach('3022', to=cap.stud.near((-10, -152, -10)),
             by=('hole', 0), orient=ID, color='white')
    # Front and rear studs hang from the common cap.
    front = m.attach('22885', to=cap.hole.near((-10, -144, -30)),
                     by=('stud', 0), orient=ID, color='white')
    back = m.attach('22885', to=cap.hole.near((10, -144, 30)),
                    by=('stud', 0), orient=spin(UP, 180), color='white')
    front_rot = spin((1, 0, 0), 90)
    back_rot = spin((1, 0, 0), -90)
    # Side plates provide wool texture with their exposed studs.
    for wall, x, rot in ((walls[0], -48, spin((0, 0, 1), -90)),
                         (walls[1], 48, spin((0, 0, 1), 90))):
        panel = m.attach('3020', to=wall.open.near((x, -134, -10)),
                         by=('hole', 6 if x < 0 else 0), orient=rot, color='white')
        # Curved slopes directly on the sides form the drooping ears.
        ear_rot = (spin((0, 0, 1), -90) @ spin(UP, 90) if x < 0
                   else spin((0, 0, 1), 90) @ spin(UP, -90))
        m.attach('11477', to=panel.stud.near((x, -134, -10)),
                 by=('hole', 1), orient=ear_rot, color='light bluish grey')
    m.attach('3031', to=back.open.near((10, -114, 40)),
             by=('hole', 8), orient=back_rot, color='white')
    # Two upright gray panels form a broad face.
    face_rot = front_rot @ spin(UP, -90)
    faces = []
    for x, index in ((-20, 1), (20, 0)):
        face = m.attach('3021', to=front.open.near((-10 if x < 0 else 10, -134, -40)),
                        by=('hole', index), orient=face_rot, color='light bluish grey')
        faces.append(face)
        m.attach('98138pz1', to=face.stud.near((-30 if x < 0 else 30, -114, -48)),
                 by=('tube', 0), orient=front_rot, color='black')
    m.attach('85984', to=faces[0].stud.near((-10, -114, -48)),
             by=('hole', 1), orient=front_rot @ spin(UP, 180),
             color='light bluish grey')
    m.attach('3031', to=faces[0].stud.near((-10, -94, -48)),
             by=('hole', 7), orient=front_rot, color='white')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
