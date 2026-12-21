from brickagent import Assembly, check, view

RB = "reddish brown"


def build():
    """Hermione Granger minifigure, rebuilt from the original using <=32 pieces.

    Bottom-up: baseplate, pleated skirt, torso with the V-neck crest, a neck
    plate, a 2x2-brick head core, a full-width tan face with the two eyes,
    then the brown hair (domed top, strands framing the face, solid back).
    """
    m = Assembly("hermione")

    # --- base + body -------------------------------------------------
    base = m.add("3958", color="black")
    skf = m.attach("3010pzl", to=base.stud.near((-30, 0, -10)), by=("hole", 0), color="dark bluish grey")
    m.attach("3010pzl", to=base.stud.near((-30, 0, 10)), by=("hole", 0), color="dark bluish grey")
    torso = m.attach("3001", to=skf.stud.near((-30, 0, -10)), by=("hole", 0), color="dark bluish grey")
    chest = m.attach("3020", to=torso.stud.near((-30, 0, -10)), by=("hole", 0), color="light bluish grey")
    collar = m.attach("3004pz3", to=chest.stud.near((-10, 0, -10)), by=("hole", 0), color="light bluish grey")
    neck = m.attach("3022", to=collar.stud.near((-10, 0, -10)), by=("hole", 0), color="light bluish grey")

    # --- head core (2x2 side-stud bricks) ----------------------------
    fl = m.attach("22885", to=neck.stud.near((-10, 0, -10)), by=("hole", 2), color="light bluish grey")
    fr = m.attach("22885", to=neck.stud.near((10, 0, -10)), by=("hole", 0), color="light bluish grey")
    bl = m.attach("22885", to=neck.stud.near((-10, 0, 10)), by=("hole", 0), yaw=180, color="light bluish grey")
    br = m.attach("22885", to=neck.stud.near((10, 0, 10)), by=("hole", 2), yaw=180, color="light bluish grey")

    # --- face + eyes -------------------------------------------------
    face = m.attach("3020", to=fl.open[0], by=("hole", 1), color="tan")
    m.attach("98138pz1", to=face.stud.near((-10, -118, -28)), color="black")
    m.attach("98138pz1", to=face.stud.near((10, -118, -28)), color="black")

    # --- hair --------------------------------------------------------
    top = m.attach("3020", to=fl.stud[0], by=("hole", 0), color=RB)
    m.attach("15068", to=top.stud.near((-30, -136, -10)), by=("hole", 2), color=RB)
    m.attach("15068", to=top.stud.near((10, -136, -10)), by=("hole", 2), color=RB)
    for s in (face.stud.near((-30, -118, -28)), face.stud.near((-30, -98, -28)),
              face.stud.near((30, -118, -28)), face.stud.near((30, -98, -28))):
        m.attach("54200", to=s, color=RB)
    m.attach("3020", to=br.open[0], by=("hole", 1), color=RB)

    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
    view(model, "render.png", az=30, el=25)
