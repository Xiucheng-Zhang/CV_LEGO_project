from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Easter sheep')
    base = model.add('3958', color='black')

    # Two hooves, bridged by the white underside.
    for x in (-30, 30):
        model.add('3004', color='light bluish grey',
                  pose=move(x, -24, 0) @ spin(UP, 90))
    model.add('3020', color='white', pose=move(0, -32, 0))
    for x, turn in ((-20, 0), (20, 0)):
        model.add('22885', color='white',
                  pose=move(x, -72, 10) @ spin(UP, turn))
    model.add('3020', color='white', pose=move(0, -80, 0))

    # Hollow-sided bricks provide both the head volume and wool-like studs.
    for z, turn in ((-10, 0), (10, 180)):
        model.add('22885', color='white',
                  pose=move(0, -120, z) @ spin(UP, turn))
    sides = []
    for x, turn in ((-30, -90), (30, 90)):
        sides.append(model.add('22885', color='white',
                     pose=move(x, -120, 0) @ spin(UP, turn)))
    roof = model.add('3031', color='white', pose=move(0, -128, 0))

    # The paired vertical plates form a broad gray face.
    face_orientation = spin((1, 0, 0), 90) @ spin((0, 1, 0), 90)
    faces = []
    for x in (-20, 20):
        faces.append(model.add('3021', color='light bluish grey',
                     pose=move(x, -90, -28) @ face_orientation))
    for face, x in zip(faces, (-30, 30)):
        model.attach('98138pz1', color='black',
                     to=face.stud.near((x, -110, -28)), by=('tube', 0))
    model.add('85984', color='light bluish grey',
              pose=move(0, -90, -28) @ (spin((1, 0, 0), 90) @ spin(UP, 180)))

    # Curved gray ears and a white curled forelock.
    for side, x, turn in zip(sides, (-40, 40), (-90, 90)):
        ear_orientation = spin((0, 0, 1), turn) @ spin((0, 1, 0), turn)
        model.attach('11477', color='light bluish grey',
                     to=side.open.near((x, -110, 10)), by=('hole', 1),
                     orient=ear_orientation)
    model.attach('49307', color='white',
                 to=roof.stud.near((10, -128, -30)), by=('hole', 0),
                 orient=spin(UP, 180))

    # One striped Easter egg on the original lime garden plate.
    garden = model.add('30565', color='lime', pose=move(80, -8, 20))
    egg = model.attach('24947', color='yellow',
                       to=garden.stud.near((90, -8, 30)), by=('tube', 0), orient=ID)
    band = model.attach('4032a', color='orange', to=egg.open[0], by=('hole', 0), orient=ID)
    model.attach('30367b', color='medium azure', to=band.stud[0], by=('hole', 0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
