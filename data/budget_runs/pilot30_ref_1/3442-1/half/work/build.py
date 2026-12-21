"""A 50-piece version of the LEGOLAND California semi truck.

Retains the original wheelbase, cab envelope, glazing, hood and exhausts.
Small trim and redundant internal supports are omitted.
"""

from brickagent import Assembly, ID, Pose, UP, check, move, spin


# Design frame: X runs from the nose toward the rear; -Y is up.
ACROSS = Pose((0, 0, 1, 0, 1, 0, -1, 0, 0))
BACKWARD = Pose((-1, 0, 0, 0, 1, 0, 0, 0, -1))
FRONT_FACE = Pose((0, 1, 0, 0, 0, -1, -1, 0, 0))


def build():
    truck = Assembly("simplified_truck")

    def add(part, color, x, y, z, orientation=ID):
        return truck.add(part, color=color, pose=move(x, y, z) @ orientation)

    # Two continuous rails tie all three axles and the cab into one body.
    for z in (-10, 10):
        add("2465", "light grey", 120, -48, z)
    for x in (0, 220, 280):
        axle = add("6157", "black", x, -32, 0, ACROSS)
        for joint in axle.hinge:
            rim = truck.attach("6014a", to=joint, by=("hinge", 0), color="white")
            truck.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="black")

    # Cab floor, mudguards and the recessed center of the front fender.
    add("3022", "black", 0, -56, 0)
    add("3031", "black", 60, -56, 0)
    add("3032", "black", 140, -56, 0, ACROSS)
    add("3788", "red", 0, -72, 0, ACROSS)
    add("3020", "black", 0, -72, 0)
    add("3710", "red", 10, -80, 0, ACROSS)

    # Separate brackets carry the bumper and the two yellow headlights.
    add("2436a", "red", -30, -56, 0, ACROSS)
    add("2431", "light grey", -52, -46, 0, FRONT_FACE)
    add("2436a", "red", -30, -80, 0, ACROSS)
    for z in (-30, 30):
        add("3024", "trans yellow", -52, -70, z, FRONT_FACE)

    # The hood's rear studs support the windscreen without an internal brick.
    add("4858", "black", 10, -104, 0, ACROSS)
    add("2437", "trans light blue", 30, -136, 0, ACROSS)
    add("3189", "red", 30, -104, -30, ACROSS)
    add("3188", "red", 30, -104, 30, ACROSS)

    # Rear door pillars also provide the hollow studs for both exhausts.
    for z, orientation in ((-30, ID), (30, BACKWARD)):
        pillar = add("4070", "red", 90, -80, z, orientation)
        truck.attach(
            "71137", to=pillar.open[0], by=("post", 0),
            orient=orientation @ spin(UP, 180), color="chrome silver",
        )
    add("3010", "red", 90, -104, 0, ACROSS)

    # Full-height sleeper walls and the sloped shoulders of the black roof.
    for z in (-50, 50):
        for y in (-80, -104):
            add("3010", "red", 140, y, z, BACKWARD)
        add("3010", "black", 140, -128, z, BACKWARD)
        add("3040b", "black", 130, -152, z, ACROSS)
    add("4215b", "black", 170, -128, 0, ACROSS)
    add("2456", "black", 160, -152, 0, ACROSS)
    add("3001", "black", 160, -176, 0, ACROSS)
    roof_hinge = add("4315", "black", 150, -184, 0, ACROSS)
    truck.attach(
        "4474", to=roof_hinge.hinge[0], by=("hinge", 0),
        orient=ACROSS, color="black",
    )

    # Match the original model's heading for the comparison renders.
    model = Assembly("California truck")
    model.add(truck, pose=spin(UP, 30))
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
