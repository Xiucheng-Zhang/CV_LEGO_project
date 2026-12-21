from brickagent import Assembly, at, spin, UP, check, view


def build():
    m = Assembly("cafe")

    # ---------- base ----------
    base = m.add("3035", color="black")            # 4x8 plate: 8 wide (x), 4 deep (z)

    # ---------- ground floor: green, 4 wide x 2 deep ----------
    m.add("98283", pose=at(x=-1, z=0.5, y=-3), color="sand green")
    m.add("3065",  pose=at(x=1,  z=0.5, y=-3), color="trans clear")     # shop window
    m.add("98283", pose=at(x=-1, z=1.5, y=-3), color="sand green")
    m.add("98283", pose=at(x=1,  z=1.5, y=-3), color="sand green")

    # ---------- story 2: blue-gray, set back one row (entrance in front) ----------
    for x in (-1, 1):
        m.add("4216", pose=at(x=x, z=1.5, y=-6), color="sand blue")

    # ---------- white trim band ----------
    m.add("3034", pose=at(x=0, z=1.0, y=-7), color="white")

    # ---------- story 3: blue-gray, full depth ----------
    for x in (-1, 1):
        for z in (0.5, 1.5):
            m.add("4216", pose=at(x=x, z=z, y=-10), color="sand blue")

    # ---------- dark sloping roof ----------
    for x in (-1, 1):
        m.add("85984", pose=at(x=x, z=0.5, y=-10), color="black")
        m.add("85984", pose=at(x=x, z=1.5, y=-10) @ spin(UP, 180), color="black")

    # ---------- cream entrance awning ----------
    awning = m.add("3022", pose=at(x=0, z=0, y=-4), color="tan")

    # ---------- large croissant hanging above the awning ----------
    mount = m.attach("15573", to=awning.stud.near((0, -32, -10)), by=("hole", 0), color="dark bluish grey")
    m.attach("33125", to=mount.open[0], by=("hole", 0), yaw=270, color="dark orange")

    # ---------- front patio ----------
    post = m.attach("64644", to=base.stud.near((-50, 0, -30)), by=("tube", 0), color="tan")
    m.attach("4740", to=post.bar[0], by=("clip", 0), color="dark tan")                     # umbrella
    m.attach("59900", to=base.stud.near((30, 0, -10)), by=("tube", 0), color="green")      # cone shrub
    m.attach("64644", to=base.stud.near((50, 0, -10)), by=("tube", 0), color="black")      # streetlamp
    m.attach("98138", to=base.stud.near((50, 0, -30)), by=("tube", 0), color="dark red")   # stool
    m.attach("3070b", to=base.stud.near((30, 0, -30)), by=("hole", 0), color="red")        # stool
    m.attach("15470", to=base.stud.near((10, 0, -30)), by=("tube", 0), color="bright pink")  # flowers

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    view(model, "view.png", az=30, el=25)
