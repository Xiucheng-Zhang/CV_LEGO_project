"""A compact six-wheel survey rover, rebuilt from the original inventory."""
from brickagent import Assembly, ID, Pose, UP, move, spin


def build():
    model = Assembly("Survey rover")
    turn = spin(UP, 90)

    # Two long rails carry all six wheel assemblies.
    for side in (-1, 1):
        rail = model.add("3895", color="black",
                         pose=move(side * 70, -24, 80) @ turn)
        for z in (0, 80, 160):
            pin = model.attach("3749", color="light grey",
                               to=rail.socket.near((side * 70, -14, z)),
                               by=("pin", 0),
                               orient=ID if side == 1 else spin(UP, 180))
            rim = model.attach("3482", color="light grey", to=pin.axle[0],
                               by=("cross", 0), orient=spin(UP, side * 90), slide=-1.25)
            model.attach("3483", color="rubber black", to=rim.fixed[0],
                         by=("fixed", 0))

    # Broad plates replace the original layered chassis.
    model.add("3034", color="white", pose=move(0, -32, 0))
    for side in (-1, 1):
        model.add("3010p04", color="white",
                  pose=move(side * 70, -48, 60) @ turn)
    model.add("3036", color="blue", pose=move(0, -56, 120))

    # The distinctive transparent, pointed driving compartment.
    nose = model.add("3939", color="trans dark blue", pose=move(0, -56, -10))
    model.attach("3939", color="trans dark blue", to=nose.stud[0],
                 by=("hole", 0), orient=ID)

    # Three large window frames provide the cabin walls in just three pieces.
    front = model.add("4033", color="blue", pose=move(0, -128, 70))
    model.attach("3855b", color="trans yellow", to=front.hinge[0],
                 by=("hinge", 0), orient=ID)
    for side in (-1, 1):
        model.add("4033", color="blue",
                  pose=move(side * 50, -128, 120) @ spin(UP, -side * 90))
    model.add("3036", color="trans yellow", pose=move(0, -136, 120))

    # Vertical plate masts lift the two dishes clear of the roof.
    mast_orientation = Pose((0, 1, 0, 1, 0, 0, 0, 0, -1))
    dish_orientation = Pose((0, 1, 0, 0, 0, -1, -1, 0, 0))
    for z in (70, 170):
        foot = model.add("4070", color="light grey",
                         pose=move(-10, -160, z) @ spin(UP, -90))
        mast = model.attach("3710", color="light grey", to=foot.open[0],
                            by=("hole", 3), orient=mast_orientation)
        model.attach("3960", color="light grey", to=mast.hole[0],
                     by=("stud", 0), orient=dish_orientation)

    # Rear-facing engine bells sit on brackets at the back of the rear deck.
    bracket_orientation = Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0))
    engine_orientation = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))
    for x in (-60, 60):
        bracket = model.add("3956", color="white",
                            pose=move(x, -36, 200) @ bracket_orientation)
        model.attach("3943b", color="black", to=bracket.hole[5],
                     by=("stud", 0), orient=engine_orientation)
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
