"""A seventeen-piece miniature of the Bricktober theater."""
from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly("Miniature Bricktober Theater")
    # The red entrance carpet ties the two pavement plates together.
    rear = model.add("3020", color="light bluish grey")
    front = model.add("3020", pose=at(z=-2), color="light bluish grey")
    turn = spin(UP, 90)
    windows = []
    for index in (0, 6):
        windows.append(model.attach("3065", to=rear.stud[index],
                                    by=("hole", 0), orient=turn,
                                    color="trans clear"))
    floor = model.attach("3020", to=windows[0].stud[0],
                         by=("hole", 0), orient=ID,
                         color="light bluish grey")
    walls = []
    for index in (0, 6):
        walls.append(model.attach("98283", to=floor.stud[index],
                                  by=("hole", 0), orient=turn,
                                  color="dark tan"))
    roof_front = model.attach("3710", to=walls[0].stud[0],
                              by=("hole", 0), orient=ID, color="dark blue")
    model.attach("3710", to=walls[0].stud[1],
                 by=("hole", 0), orient=ID, color="dark blue")
    holder = model.attach("87087", to=roof_front.stud[1],
                          by=("hole", 0), orient=ID, color="white")
    model.attach("6091", to=holder.stud[0],
                 by=("hole", 1), orient=ID, color="white")
    # Turn the long white plate upright, with its studs facing the street.
    sign_orientation = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    sign = model.attach("3710", to=holder.open[0],
                        by=("hole", 1), orient=sign_orientation, color="white")
    for stud in sign.stud:
        model.attach("6141", to=stud, by=("tube", 0), color="trans yellow")
    model.attach("3069b", to=front.stud[3],
                 by=("hole", 0), orient=turn, color="red")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
