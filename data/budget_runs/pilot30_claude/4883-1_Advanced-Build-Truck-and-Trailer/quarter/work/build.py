from brickagent import Assembly, UP, check, move, spin

R90 = spin(UP, 90)
R180 = spin(UP, 180)


def wheel_pair(model, holder, tyre):
    """Rims and tyres on both pins of a 6249 wheel holder."""
    for i in (0, 1):
        rim = model.attach("51377", to=holder.pin[i], by=("socket", 0), flip=(i == 1), color="metallic silver")
        model.attach(tyre, to=rim.fixed[0], by=("fixed", 0), color="rubber black")


def build():
    m = Assembly("truck_and_trailer")

    # ---------------- truck chassis ----------------
    front = m.add("6249", pose=move(0, -32, -40), color="dark bluish grey")
    rear1 = m.add("6249", pose=move(0, -32, 80), color="dark bluish grey")
    rear2 = m.add("6249", pose=move(0, -32, 160), color="dark bluish grey")
    wheel_pair(m, front, "30648")
    wheel_pair(m, rear1, "30391")
    wheel_pair(m, rear2, "30391")
    m.add("3029", pose=move(0, -40, 60) @ R90, color="black")       # chassis 4x12

    # ---------------- cab ----------------
    m.add("3010", pose=move(0, -64, -50), color="red")              # lower front
    m.add("3032", pose=move(0, -72, -20), color="red")              # cab floor 6x4
    m.add("3010", pose=move(50, -96, -20) @ R90, color="red")       # sides
    m.add("3010", pose=move(-50, -96, -20) @ R90, color="red")
    m.add("3010", pose=move(0, -96, -50), color="red")              # front under windscreen
    m.add("4176", pose=move(0, -144, -30), color="trans brown")     # windscreen
    m.add("4864a", pose=move(50, -144, 0) @ R90, color="trans brown")
    m.add("4864a", pose=move(-50, -144, 0) @ R90, color="trans brown")
    m.add("3032", pose=move(0, -152, -20), color="red")             # roof
    m.add("43710", pose=move(30, -176, 10), color="red")
    m.add("43711", pose=move(-30, -176, 10), color="red")
    m.add("3039", pose=move(0, -176, -30), color="red")
    br = m.add("2436a", pose=move(0, -160, 10) @ R180, color="red")
    m.attach("3032", to=br.open[0], by=("hole", 7), color="red")   # cab back wall

    # ---------------- trailer ----------------
    # narrow 2x12 neck rides on the truck's rear chassis studs
    m.add("2445", pose=move(0, -48, 280) @ R90, color="black")
    m.add("45677", pose=move(0, -64, 190) @ R180, color="red")      # gooseneck fairing
    m.add("3035", pose=move(0, -40, 460) @ R90, color="black")      # deck
    m.add("3032", pose=move(0, -32, 440) @ R90, color="dark bluish grey")
    m.add("3032", pose=move(0, -32, 560) @ R90, color="dark bluish grey")
    m.add("3010", pose=move(0, -56, 610), color="red")              # rear bumper
    t1 = m.add("6249", pose=move(0, -24, 420), color="dark bluish grey")
    t2 = m.add("6249", pose=move(0, -24, 500), color="dark bluish grey")
    t3 = m.add("6249", pose=move(0, -24, 580), color="dark bluish grey")
    for t in (t1, t2, t3):
        wheel_pair(m, t, "30648")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
