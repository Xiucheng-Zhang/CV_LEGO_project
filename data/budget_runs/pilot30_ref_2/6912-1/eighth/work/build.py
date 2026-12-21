"""Sixteen-piece Super Soarer, retaining its wings, cockpit and tall tail."""
from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly("Super Soarer - 16 pieces")
    along = spin(UP, 90)
    body = model.add("3034", color="black", pose=at(z=1) @ along)
    right = model.attach("50304", to=body.stud.near((10, 0, 90)),
                         by=("hole", 2), orient=along, color="yellow")
    left = model.attach("50305", to=body.stud.near((-10, 0, 90)),
                        by=("hole", 16), orient=spin(UP, -90), color="yellow")
    rear = model.attach("3832", to=right.stud[1], by=("hole", 0),
                        orient=along, color="yellow")
    tail = model.attach("2419", to=rear.stud.near((-10, -16, 270)),
                        by=("hole", 3), orient=ID, color="yellow")

    model.attach("30602", to=body.stud.near((-10, 0, -10)),
                 by=("hole", 0), orient=ID, color="trans brown")
    nose_mount = model.attach("44728", to=body.stud.near((-10, 0, -50)),
                              by=("hole", 0), orient=ID, color="white")
    model.attach("3942b", to=nose_mount.open[0], by=("hole", 1),
                 orient=spin((1, 0, 0), 90), color="black")

    # Broad trailing-edge plates give the main wings a fuller outline.
    right_trailing = model.attach("3832", to=right.hole[16],
                                  by=("stud", 0), orient=ID, color="yellow")
    model.attach("3832", to=left.hole[7],
                 by=("stud", 18), orient=ID, color="yellow")
    model.attach("3795", to=rear.stud.near((10, -16, 110)),
                 by=("hole", 0), orient=along, color="white")
    fin_mount = model.attach("3794b", to=tail.stud[4],
                             by=("hole", 0), orient=ID, color="white")
    lower_fin = model.attach("3040b", to=fin_mount.open[0],
                             by=("hole", 1), orient=ID, color="yellow")
    upper_fin = model.attach("3040b", to=lower_fin.stud[0],
                             by=("hole", 0), orient=ID, color="yellow")
    model.attach("54200", to=upper_fin.stud[0],
                 by=("hole", 0), orient=ID, color="trans red")
    # The belly block and nose bracket give the model a level resting surface.
    model.attach("3003", to=right_trailing.hole.near((10, 8, 130)),
                 by=("stud", 2), orient=ID, color="yellow")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
