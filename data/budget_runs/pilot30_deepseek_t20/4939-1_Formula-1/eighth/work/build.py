"""A 17-piece redesign of the yellow Formula-1 racer.

Four wheels (the original's tyre + grey hub + the pin-brick that holds them) carry the
car.  Five more pieces shape the body: a wide low front wing, a long yellow floorplate,
a pointed yellow nose over the wing, a wing spanning the tail, and the dark chassis that
ties it all together.
"""
from brickagent import Assembly, at, spin, UP


def _wheel():
    """tyre + hub + pin-brick, exactly the way the original mounts a wheel."""
    unit = Assembly("wheel")
    brick = unit.add("2458", color="light bluish grey")
    hub = unit.attach("55981", to=brick.pin[0], by=("socket", 0), color="light bluish grey")
    unit.attach("30648", to=hub.fixed[0], by=("fixed", 0), color="rubber black")
    return unit, brick.hole[0], brick.hole[1]


def build():
    unit, hole_right, hole_left = _wheel()

    model = Assembly("model")
    chassis = model.add("2445", pose=spin(UP, 90), color="dark bluish grey")

    # four wheels, each hung on the corner studs of the chassis
    for x, z, yaw in ((10, 50, 0), (-10, 50, 180), (10, -70, 0), (-10, -70, 180)):
        hole = hole_right if yaw == 0 else hole_left
        model.attach(unit, to=chassis.stud.near((x, 0, z)), by=hole, yaw=yaw)

    model.add("3035", pose=at(y=-1, z=7), color="dark bluish grey")          # wide low front wing
    model.add("3034", pose=at(y=-4) @ spin(UP, 90), color="yellow")           # long yellow body
    model.add("3298", pose=at(y=-4, z=7.5) @ spin(UP, 180), color="yellow")   # pointed nose
    model.add("3666", pose=at(y=-1, z=-5.5), color="yellow")                  # wing across the tail
    return model


if __name__ == "__main__":
    import os
    from brickagent import check, connections, parts, view, write

    model = build()
    check(model)
    print("parts:", len(parts(model)), "components:", len(connections(model).components))
    write(model, "model.mpd")
    os.makedirs("_r", exist_ok=True)
    for i, a in enumerate((30, 120, 210, 300)):
        view(model, f"_r/mine_{i}.png", az=a, el=25, width=700, height=500)
