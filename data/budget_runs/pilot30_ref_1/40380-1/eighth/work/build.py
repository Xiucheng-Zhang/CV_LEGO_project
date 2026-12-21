"""A compact, 24-piece Easter sheep using only the original inventory."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("Easter sheep")
    front = spin((1, 0, 0), 90)
    back = spin((1, 0, 0), -90)
    base = model.add("3958", color="black")

    # Two feet support a broad woolly body.
    feet = []
    for x in (-30, 30):
        feet.append(model.attach("3004", to=base.stud.near((x, 0, -10)),
                                 by=("hole", 0), orient=spin(UP, 90),
                                 color="light bluish grey"))
    floor = model.attach("3020", to=feet[0].stud.near((-30, -24, -10)),
                         by=("hole", 0), orient=ID, color="white")

    # Front and back columns provide a solid white core and panel mounts.
    columns = []
    for z, orientation in ((-10, ID), (10, spin(UP, 180))):
        target = floor.stud.near((-10 if z < 0 else 10, -32, z))
        column = []
        for _ in range(3):
            brick = model.attach("22885", to=target, by=("hole", 0),
                                 orient=orientation, color="white")
            column.append(brick)
            target = brick.stud[0]
        columns.append(column)
    cap = model.attach("3031", to=columns[0][-1].stud[0],
                       by=("hole", 5), orient=ID, color="white")

    # Large studded plates replace the original individual wool curls.
    panels = []
    for column, orientation in zip(columns, (front, back)):
        lower = model.attach("3020", to=column[0].open[0],
                             by=("hole", 3 if orientation is front else 4),
                             orient=orientation, color="white")
        upper = model.attach("3031", to=column[2].open[0],
                             by=("hole", 7 if orientation is front else 8),
                             orient=orientation, color="white")
        panels.append(upper)

    head = panels[0]
    face_orientation = front @ spin(UP, 90)
    face = model.attach("3021", to=head.stud.near((-10, -142, -28)),
                        by=("hole", 5), orient=face_orientation,
                        color="light bluish grey")
    for x in (-30, 30):
        model.attach("98138pz1", to=head.stud.near((x, -102, -28)),
                     by=("tube", 0), orient=front, color="black")
    model.attach("85984", to=face.stud.near((-10, -102, -36)),
                 by=("hole", 1), orient=front @ spin(UP, 180), color="light bluish grey")
    for x in (-30, 30):
        model.attach("11477", to=head.stud.near((x, -142, -28)),
                     by=("hole", 1), orient=front @ spin(UP, 180),
                     color="light bluish grey")

    # A two-piece Easter egg retains the original bright side decoration.
    lawn = model.attach("30565", to=base.stud.near((50, 0, -30)),
                        by=("hole", 0), orient=ID, color="lime")
    egg = model.attach("24947", to=lawn.stud.near((90, -8, 10)),
                       by=("tube", 0), orient=ID, color="yellow")
    model.attach("30367b", to=egg.open[0], by=("hole", 0),
                 orient=ID, color="medium azure")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
