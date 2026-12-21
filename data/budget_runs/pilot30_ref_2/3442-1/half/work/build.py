"""A pared-back six-wheel LEGOLAND tractor, using the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    truck = Assembly("truck")
    # Coordinates: X across the truck, Z from its nose to its rear, -Y up.
    def put(stem, color, x, y, z, turn=0):
        return truck.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    # The two long rails replace most of the small chassis reinforcement.
    put("2465", "light grey", -10, -48, 120, 90)
    put("2465", "light grey", 10, -48, 120, 90)
    for z in (0, 220, 280):
        axle = put("6157", "black", 0, -32, z)
        for side in (0, 1):
            rim = truck.attach("6014a", to=axle.hinge[side],
                               by=("hinge", 0), color="white")
            truck.attach("6015", to=rim.fixed[0],
                         by=("fixed", 0), color="black")

    put("3022", "black", 0, -56, 0)
    put("3031", "black", 0, -56, 60)
    put("3032", "black", 0, -56, 140)
    put("3788", "red", 0, -72, 0)
    put("3710", "red", 0, -80, 10)

    # The hood supports the windshield; the doors stand on the cab floor.
    front = put("2436a", "red", 0, -80, -30)
    for i in (0, 3):
        truck.attach("3024", to=front.open[i], by=("hole", 0),
                     color="trans yellow")
    truck.attach("2412b", to=front.open[1], by=("hole", 0),
                 color="chrome silver")
    bumper = put("2436a", "red", 0, -56, -30)
    truck.attach("2431", to=bumper.open[0], by=("hole", 0),
                 color="light grey")
    put("4858", "black", 0, -104, 10)
    put("2437", "trans light blue", 0, -136, 30)
    put("3188", "red", -30, -104, 30)
    put("3189", "red", 30, -104, 30)

    # Broad sleeper sides retain the original red/black color split.
    for x in (-50, 50):
        for y, color in ((-80, "red"), (-104, "red"), (-128, "black")):
            put("3010", color, x, y, 140, 90)
    put("4215b", "black", 0, -128, 170)
    put("2456", "black", 0, -152, 160)
    for x in (-50, 50):
        put("3040b", "black", x, -152, 130)
    put("3001", "black", 0, -176, 160)
    roof_hinge = put("4315", "black", 0, -184, 150)
    truck.attach("4474", to=roof_hinge.hinge[0], by=("hinge", 0),
                 orient=ID, color="black")

    for x, turn in ((-30, -90), (30, 90)):
        mount = put("4070", "red", x, -80, 90, turn)
        truck.attach("71137", to=mount.clip[0], by=("bar", 2), slide=-5.5,
                     orient=spin(UP, -turn), color="chrome silver")

    put("3068b", "black", 0, -56, 260)

    # Preserve the original presentation angle.
    model = Assembly("reduced_truck")
    model.add(truck, pose=move(24.024, 0, -7) @ spin(UP, -60))
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
