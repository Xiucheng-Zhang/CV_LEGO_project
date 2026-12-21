from brickagent import Assembly, ID, UP, move, spin, check

ALONG_Z = spin(UP, 90)


def wheel(truck, axle, side):
    rim = truck.attach("6014a", to=axle.hinge[side], by=("hinge", 0), color="white")
    truck.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="black")


def truck():
    """Truck in its own frame: runs along Z, front toward -Z, centred on X=0."""
    t = Assembly("truck")

    # chassis: two grey 1x16 bricks side by side (rows z=-150..150)
    left = t.add("2465", pose=move(-10, -48, 0) @ ALONG_Z, color="light grey")
    t.add("2465", pose=move(10, -48, 0) @ ALONG_Z, color="light grey")

    # axles under the chassis: front and rear
    for z in (-100, 130):
        axle = t.attach("6157", to=left.hole.near((-10, -24, z - 10)), by=("stud", 0),
                        orient=ID, color="black")
        wheel(t, axle, 0)
        wheel(t, axle, 1)

    # front: red mudguard over the front wheels, black wedge hood on it
    guard = t.attach("3788", to=left.stud.near((-10, -48, -110)), by=("hole", 0),
                     orient=ID, color="red")
    hood = t.attach("4858", to=guard.stud.near((-30, -64, -110)), by=("hole", 2),
                    orient=ID, color="black")
    t.attach("2437", to=hood.stud[0], by=("hole", 0), orient=ID,
              color="trans light blue")

    # sleeper box
    t.add("3032", pose=move(0, -56, 20), color="black")
    # sleeper sides: the two doors, hinged at the back
    t.add("3189", pose=move(-50, -104, 50) @ spin(UP, 180), color="red")
    t.add("3188", pose=move(50, -104, 50) @ spin(UP, 180), color="red")
    # cab sides behind the windscreen
    for x in (-30, 30):
        t.add("3010", pose=move(x, -80, -20) @ ALONG_Z, color="red")
    # back wall of the sleeper
    t.add("4215b", pose=move(0, -128, 50), color="black")
    t.add("3001", pose=move(0, -152, 40), color="black")
    t.add("3710", pose=move(0, -160, 30), color="black")
    hinge = t.add("4315", pose=move(0, -168, 30), color="black")
    t.attach("4474", to=hinge.hinge[0], by=("hinge", 0), orient=ID, color="black")
    return t


def build():
    model = Assembly("model")
    model.add(truck(), pose=spin(UP, -60) @ move(18, 0, 137))
    return model


if __name__ == "__main__":
    m = build()
    check(m)
