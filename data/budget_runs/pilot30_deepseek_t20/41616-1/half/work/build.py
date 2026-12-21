"""Hermione Granger, rebuilt small from the parts of the original model."""

from brickagent import Assembly, UP, move, spin


def build():
    m = Assembly("hermione")

    # ---- base plate 6x6 (top surface at y=0) ------------------------------
    base = m.add("3958", color="black")

    # ---- pleated skirt: side-stud bricks, front and back walls ------------
    for x, z, s in ((-20, -30, 0), (20, -30, 0), (-20, 30, 180), (20, 30, 180)):
        m.add("22885", pose=move(x, -40, z) @ spin(UP, s), color="light bluish grey")

    # ---- waist: 4x4 plates ------------------------------------------------
    m.add("3020", pose=move(0, -48, -20), color="light bluish grey")
    m.add("3020", pose=move(0, -48, 20), color="dark bluish grey")

    # ---- torso ------------------------------------------------------------
    m.add("3005", pose=move(-30, -72, -30), color="light bluish grey")
    m.add("3005", pose=move(30, -72, -30), color="light bluish grey")
    m.add("3004pz3", pose=move(0, -72, -30), color="light bluish grey")  # Gryffindor tie
    m.add("3001", pose=move(0, -72, 0), color="dark bluish grey")

    # ---- head: two stacked rings of side-stud bricks ----------------------
    lower, upper = [], []
    for y in (-112, -152):
        row = []
        for x in (-20, 20):
            row.append(m.add("22885", pose=move(x, y, -30), color="light bluish grey"))
            row.append(m.add("22885", pose=move(x, y, 10) @ spin(UP, 180),
                             color="light bluish grey"))
        (lower if y == -112 else upper).extend(row)

    # hair over the upper ring, tan face on the lower ring
    m.attach("3710", to=upper[0].open[0], by=("hole", 0), color="reddish brown")
    m.attach("3710", to=upper[0].open[2], by=("hole", 0), color="reddish brown")
    face = m.attach("3710", to=lower[0].open[0], by=("hole", 0), color="tan")
    chin = m.attach("92593", to=lower[0].open[2], by=("hole", 0), color="tan")
    m.attach("98138pz1", to=face.stud[-1], by=("tube", 0), color="black")
    m.attach("98138pz1", to=face.stud[0], by=("tube", 0), color="black")

    # hair over the top of the head
    for x in (-20, 20):
        m.add("15068", pose=move(x, -152, -20), color="reddish brown")
        m.add("3023b", pose=move(x, -160, 10), color="reddish brown")
    for x in (-30, -10, 10, 30):
        m.add("54200", pose=move(x, -160, 10), color="reddish brown")
    # hair down the back
    m.attach("3710", to=upper[1].open[0], by=("hole", 0), color="reddish brown")

    # ---- wand held at the side --------------------------------------------
    hand = m.attach("11476", to=base.stud[1], by=("hole", 0), yaw=90, color="tan")
    m.attach("30374", to=hand.clip[0], by=("bar", 0), color="dark brown")

    return m


if __name__ == "__main__":
    from brickagent import check, view
    model = build()
    check(model)
    view(model, "render.png")
