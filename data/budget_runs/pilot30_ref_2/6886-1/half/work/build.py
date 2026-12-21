"""57-piece Galactic Peace Keeper, using only the original inventory."""
from brickagent import Assembly, ID, Pose, check


IDENTITY = (1, 0, 0, 0, 1, 0, 0, 0, 1)
TURN = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RIGHT = (0, 0, 1, 0, 1, 0, -1, 0, 0)
LEFT = (0, 0, -1, 0, 1, 0, 1, 0, 0)
REAR = (1, 0, 0, 0, 0, 1, 0, -1, 0)


def build():
    model = Assembly("Galactic Peace Keeper - reduced")

    def put(stem, color, xyz, rot=IDENTITY):
        return model.add(stem, color=color, pose=Pose(rot, xyz))

    # Longitudinal chassis, flared underside, and tapered nose.
    put("3034", 1, (0, 0, -2), RIGHT)
    for z in (-22, 78):
        put("4854", 1, (0, -24, z), LEFT)
    put("3747a", 1, (0, -24, -72))
    for z in (-72, 88):
        put("3460", 0, (0, -32, z))
    for x in (-30, 30):
        put("3666", 0, (x, -32, -2), LEFT)
    put("4856", 0, (0, -48, -132), TURN)
    put("2450", 0, (50, -56, -132))
    put("2450", 0, (-50, -56, -132), RIGHT)
    put("4859", 0, (0, -56, -202))

    # Printed side shells hang from the rear crossmember.
    for side in (-1, 1):
        put("3794a", 0, (side * 60, -40, 88))
        put("4070", 1, (side * 60, -64, 88))
    left_panel = put("2468p53", 0, (-60, -54, -54),
                     (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    right_panel = put("2468p54", 0, (60, -54, -54),
                      (0, 0, -1, -1, 0, 0, 0, 1, 0))
    for panel in (left_panel, right_panel):
        mount = model.attach("3024", to=panel.open[0], by=("hole", 0), color=1)
        model.attach("6141", to=mount.stud[0], by=("tube", 0), color=36)

    # Compact bulkhead supports both the original canopy and the rear capsule.
    put("3710", 1, (0, -40, 8))
    put("3001", 0, (0, -64, 18), TURN)
    put("3023b", 0, (0, -72, 8), TURN)
    put("3023b", 1, (0, -80, 8))
    put("3004", 1, (0, -104, 8))
    hinge = put("4315", 1, (0, -112, 8))
    model.attach("2507", to=hinge.hinge[0], by=("hinge", 0), orient=ID, color=36)

    # Direct side-stud mounting makes the capsule part of the same rigid object.
    for side in (-1, 1):
        sideways = (0, 0, side, -side, 0, 0, 0, -1, 0)
        put("4070", 1, (side * 30, -88, 28), TURN)
        put("2362ap53" if side > 0 else "2362ap54", 0,
            (side * 30, -88, 114), sideways)
        put("3004", 1, (side * 30, -88, 138), sideways)
        put("3023b", 1, (side * 30, -88, 154), sideways)
        put("4590", 0, (side * 30, -88, 162), sideways)
    put("3020", 0, (0, -88, 42), REAR)
    put("4857", 1, (0, -88, 146), REAR)
    for x in (-10, 10):
        put("3957a", 36, (x, -98, 50), REAR)

    # Fixed wings replace the original articulated roots.
    for side in (-1, 1):
        put("3710", 0, (side * 60, -24, 28))
        wing = put("2450", 1, (side * 110, -32, 48), LEFT if side < 0 else TURN)
        gun = put("4733", 0, (side * 130, -56, 28))
        model.attach("4589", to=gun.open[2], by=("tube", 0), color=36)
        holder = model.attach("4592", to=gun.open[1 if side < 0 else 4],
                              by=("tube", 0), color=0)
        lever_orientation = Pose((0, 0, side, side, 0, 0, 0, 1, 0))
        model.attach("4593", to=holder.hinge[0], by=("hinge", 0),
                     orient=lever_orientation, color=0)
        model.attach("6141", to=wing.stud[0], by=("tube", 0), orient=ID, color=36)

    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
