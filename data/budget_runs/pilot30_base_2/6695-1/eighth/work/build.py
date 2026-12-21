"""A compact thirteen-piece version of the Shell tanker."""
from brickagent import Assembly, ID, UP, spin, move


def build():
    model = Assembly("Compact Shell tanker")
    lengthwise = spin(UP, 90)
    chassis = model.add("3832", color="black", pose=lengthwise)

    # Two complete wheel holders and four of the original treaded tires.
    for z in (-50, 70):
        axle = model.attach(
            "122c01", to=chassis.hole.near((-10, 8, z)),
            by=("stud", 0), orient=ID, color="black",
        )
        for x in (-32, 32):
            model.add("4084", pose=move(x, 14, z + 10) @ spin(UP, 90 if x < 0 else -90), color="black")

    windscreen = model.attach(
        "3823", to=chassis.stud.near((-10, 0, -90)),
        by=("hole", 2), orient=ID, color="trans clear",
    )
    model.attach("4213", to=windscreen.open[0], by=("hole", 0),
                 orient=ID, color="white")

    belly = model.attach(
        "3795", to=chassis.stud.near((-10, 0, -10)),
        by=("hole", 1), orient=lengthwise, color="yellow",
    )
    tank = model.attach(
        "3001", to=belly.stud.near((-10, -8, 30)),
        by=("hole", 1), orient=lengthwise, color="white",
    )
    model.attach("3037", to=tank.stud.near((-10, -32, 90)),
                 by=("hole", 1), orient=spin(UP, -90), color="white")
    model.attach("3037", to=tank.stud.near((10, -32, 30)),
                 by=("hole", 1), orient=lengthwise, color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
