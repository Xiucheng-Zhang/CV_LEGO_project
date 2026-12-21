"""A fourteen-piece, open-wheel version of the Extreme Engines racer."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("minimal_extreme_engine")
    # Keep the original long backbone and full-size, four-wheel stance.
    chassis = model.add("4282", color="light bluish grey", pose=spin(UP, 90))
    # One bearing brick per axle leaves one piece for the broad white nose.
    for stem, z, socket_index, hole_index in (("3700", -90, 0, 2), ("3701", 110, 2, 6)):
        carrier = model.attach(
            stem, to=chassis.stud.near((10, 0, z)),
            by=("hole", hole_index), orient=spin(UP, 90), color="dark bluish grey")
        # Offset the axle back to the vehicle centreline.
        axle = model.attach("44294", to=carrier.socket[socket_index], by=("axle", 0),
                            orient=ID, slide=-10, color="light bluish grey")
        for side in (-1, 1):
            rim = model.attach("55982", to=axle.axle[0], by=("cross", 0),
                               orient=spin(UP, 90 * side), slide=-50 * side,
                               color="white")
            model.attach("89201", to=rim.fixed[0], by=("fixed", 0), color="rubber black")
    model.attach("93589", to=chassis.stud.near((-10, 0, -150)),
                 by=("hole", 7), orient=ID, color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
