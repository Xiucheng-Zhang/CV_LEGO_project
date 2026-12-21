from brickagent import Assembly, UP, ID, at, spin, move, check


def build():
    model = Assembly("repair truck")
    # Chassis: 4x12 plate running along Z (front of the truck at -Z).
    base = model.add("3029", pose=move(0, -16, 0) @ spin(UP, 90), color="light bluish grey")

    # Wheel holders under the chassis, pins pointing outward, with rims.
    for z in (-80, 80):
        for side in (-1, 1):
            hx = 20 * side
            rot = ID if side > 0 else spin(UP, 180)
            holder = model.add("4488", pose=move(hx, -8, z) @ rot, color="black")
            model.attach("6014a", to=holder.hinge[0], by=("hinge", 0), color="light bluish grey")

    # Cab: inverted double slope front wall, windscreen, curved roof.
    model.add("3010", pose=move(0, -40, -110), color="yellow")
    front2 = model.add("52501", pose=move(0, -64, -110) @ spin(UP, 90), color="yellow")
    ws = model.attach("4176", to=front2.open.near((-50, -64, -110)), by=("hole", 0),
                      orient=ID, color="trans brown")
    model.attach("52031", to=ws.open.near((-30, -112, -100)), by=("hole", 7),
                 orient=ID, color="yellow")
    return model


if __name__ == "__main__":
    m = build()
    check(m)
