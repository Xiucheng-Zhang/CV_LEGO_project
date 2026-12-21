from brickagent import Assembly, ID, check, move, spin, UP

# The original truck runs along world direction (cos30, 0, sin30); its chassis
# rails sit at local u=137 (along the truck), v=-8/-28 (across), top at y=-48.
C, S = 0.866019052628739, 0.500011000363013


def truck():
    """Truck in its own frame: length along X, front toward -X."""
    t = Assembly("truck_local")
    # chassis: one light grey 1x16 rail
    rail = t.add("2465", color="light grey")

    def axle(hole_index):
        holder = t.attach("6157", to=rail.hole[hole_index], by=("stud", 0),
                          orient=spin(UP, 90), color="black")
        for k in (0, 1):
            rim = t.attach("6014a", to=holder.hinge[k], by=("hinge", 0), color="white")
            t.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="black")

    axle(2)   # front axle, centred at local x=-120 (original u=17)
    axle(14)  # rear axle, centred at local x=+120 (between the original twin rear axles)

    # cab: tall black 1x4x3 panel along the rail, black 4x6 roof on top
    panel = t.attach("4215b", to=rail.stud[6], by=("hole", 0), orient=ID, color="black")
    t.attach("3032", to=panel.open[0], by=("hole", 5), orient=ID, color="black")
    return t


def build():
    model = Assembly("model")
    u, v = 137.0, -8.0
    x, z = u * C - v * S, u * S + v * C
    model.add(truck(), pose=move(x, -48, z) @ spin(UP, 30))
    return model


if __name__ == "__main__":
    check(build())
