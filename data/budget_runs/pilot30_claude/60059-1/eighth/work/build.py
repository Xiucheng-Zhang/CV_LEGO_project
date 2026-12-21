from brickagent import Assembly, UP, check, move, spin

F = -240       # front axle z (cab faces -z)
R = 20         # rear axle z
RAIL_Z = -120  # rails' centre: stud rows at z = -270 .. 30
RAIL_TOP = -24
TURN = spin(UP, 90)
BACK = spin(UP, 180)
YAW = 335      # boom angle


def build():
    m = Assembly("logging truck")

    # wheel holders, pins pointing outward
    holders = [
        m.add("4488", pose=move(20, 0, F), color="black"),
        m.add("4488", pose=move(-20, 0, F) @ BACK, color="black"),
        m.add("4488", pose=move(20, 0, R), color="black"),
        m.add("4488", pose=move(-20, 0, R) @ BACK, color="black"),
    ]
    # chassis: two 1x16 bricks seated on the holders
    m.add("2465", pose=move(10, RAIL_TOP, RAIL_Z) @ TURN, color="black")
    m.add("2465", pose=move(-10, RAIL_TOP, RAIL_Z) @ TURN, color="black")

    for h in holders:
        rim = m.attach("6014a", to=h.hinge[0], by=("hinge", 0), color="light bluish gray")
        m.attach("87697", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # cab: floor plate, windscreen in front, side panels behind, curved roof on the panels
    floor = RAIL_TOP - 8
    m.add("3032", pose=move(0, floor, -260), color="green")
    m.add("4176", pose=move(0, floor - 48, -270), color="trans clear")
    m.add("87544", pose=move(50, floor - 72, -240) @ TURN, color="green")
    m.add("87544", pose=move(-50, floor - 72, -240) @ spin(UP, -90), color="green")
    m.add("52031", pose=move(0, floor - 72 - 16, -230), color="green")

    # crane at the rear: round column and a two-piece hinged boom
    cz = R + 20
    m.add("3941", pose=move(0, RAIL_TOP - 24, cz), color="yellow")
    col = m.add("3941", pose=move(0, RAIL_TOP - 48, cz), color="yellow")
    arm = m.attach("30387", to=col.stud.near((10, 0, cz + 10)), by=("hole", 3), orient=TURN,
                   color="yellow")
    m.attach("30387", to=arm.hinge.near((10, -60, -300)), by=("hinge", 0), yaw=YAW, color="yellow")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
