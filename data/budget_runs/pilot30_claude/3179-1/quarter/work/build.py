from brickagent import Assembly, ID, UP, check, move, spin

DG = "dark bluish grey"
LG = "light bluish grey"
R90 = spin(UP, 90)
RM90 = spin(UP, -90)
R180 = spin(UP, 180)


def build():
    m = Assembly("repair_truck")

    # Chassis: 4x12 plate running along Z (front = -Z).
    m.add("3029", pose=move(0, -16, 0) @ R90, color=LG)

    # Wheels: 2x2 wheel-pin plates under the chassis, rims and tyres.
    for wz in (-80, 80):
        for side in (1, -1):
            holder = m.add("4488", pose=move(side * 20, -8, wz) @ (ID if side > 0 else R180),
                           color="black")
            rim = m.attach("6014a", to=holder.hinge[0], by=("hinge", 0), color=LG)
            m.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # Mudguards on the chassis edges.
    for wz in (-80, 80):
        for side in (1, -1):
            m.add("50745", pose=move(side * 40, -40, wz) @ (R90 if side > 0 else RM90), color=DG)

    # Cab: front filler, hood slopes, windscreen and roof.
    m.add("3002", pose=move(0, -40, -90) @ R90, color=LG)
    for x in (-40, 0, 40):
        m.add("3039", pose=move(x, -64, -90), color="yellow")
    m.add("4176", pose=move(0, -112, -70), color="trans brown")
    m.add("52031", pose=move(0, -128, -10), color="yellow")

    # Rear bed with cupboards.
    m.add("3033", pose=move(0, -48, 60) @ R90, color=DG)
    for z in (70, 130):
        m.add("4532", pose=move(-40, -96, z) @ RM90, color=LG)
    return m


if __name__ == "__main__":
    from brickagent import view
    model = build()
    check(model)
    view(model, "preview.png")
