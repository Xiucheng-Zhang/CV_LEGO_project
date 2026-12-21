"""A 25-piece six-wheel tractor, using only the original truck's inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly("reduced_truck")
    along = spin(UP, 90)

    # One long frame member ties all three axles and the cab together.
    frame = truck.add("2465", color="light grey", pose=move(-10, 0, 0) @ along)
    for z in (-120, 80, 140):
        axle = truck.attach("6157", color="black",
            to=frame.hole.near((-10, 24, z - 10)), by=("stud", 0), orient=ID)
        for side in range(2):
            rim = truck.attach("6014a", color="white", to=axle.hinge[side],
                               by=("hinge", 0))
            truck.attach("6015", color="black", to=rim.fixed[0],
                         by=("fixed", 0))

    # The wide crossmember also supplies the two projecting cab steps.
    floor = truck.attach("2456", color="black",
        to=frame.stud.near((-10, 0, -10)), by=("hole", 4), orient=ID)
    hood_floor = truck.attach("3010", color="red",
        to=frame.stud.near((-10, 0, -90)), by=("hole", 1), orient=ID)
    walls = []
    for x in (-30, 30):
        walls.append(truck.attach("3010", color="red",
            to=floor.stud.near((x, -24, -10)), by=("hole", 1), orient=along))

    back = truck.attach("4215b", color="black", to=walls[0].stud[-1],
                        by=("hole", 0), orient=ID)
    roof_hinge = truck.attach("4315", color="black", to=back.open[0],
                              by=("hole", 0), orient=ID)
    truck.attach("4474", color="black", to=roof_hinge.hinge[0],
                 by=("hinge", 0), orient=ID)
    hood = truck.attach("4858", color="black",
        to=hood_floor.stud.near((-30, -24, -90)), by=("hole", 2), orient=ID)
    truck.attach("2437", color="trans light blue", to=hood.stud[0],
                 by=("hole", 0), orient=ID)

    model = Assembly("model")
    model.add(truck, pose=spin(UP, -60))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
