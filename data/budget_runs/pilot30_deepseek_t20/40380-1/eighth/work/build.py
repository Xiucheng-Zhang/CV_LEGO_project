from brickagent import Assembly, UP, at, spin, ID


def build():
    """A woolly sheep (white, fluffy body with a grey face and black eyes) standing on a
    dark base, with a grassy patch holding two eggs and a flower."""
    m = Assembly("sheep")
    base = m.add("3958", color="black")  # 6x6 plate

    # grassy ground overhanging the right corner of the base
    grass = m.attach("30565", to=base.stud.near((30, 0, 50)), by=("hole", 5), color="lime")

    # --- body core (left of the base) ---
    lower = m.attach("3020", to=base.stud.near((-50, 0, -10)), by=("hole", 0), color="white")
    mid1 = m.attach("22885", to=lower.stud[0], by=("hole", 0), color="white")
    mid2 = m.attach("22885", to=mid1.stud[0], by=("hole", 0), color="white")
    top = m.attach("3020", to=mid2.stud[0], by=("hole", 0), color="white")

    # --- wool on top ---
    for i in range(8):
        if i % 2 == 0:
            m.attach("98138", to=top.stud[i], by=("tube", 0), color="white")
        else:
            m.attach("6141", to=top.stud[i], by=("tube", 0), color="white")
    # wool on the sides
    m.attach("98138", to=mid2.open[0], by=("tube", 0), color="white")
    m.attach("98138", to=mid2.open[1], by=("tube", 0), color="white")
    m.attach("98138", to=mid1.open[2], by=("tube", 0), color="white")

    # --- head: vertical grey face on the side studs of the lower body block ---
    face = m.attach("3021", to=mid1.open[0], by=("hole", 0), color="light bluish grey")
    m.attach("98138pz1", to=face.stud[2], by=("tube", 0), color="black")
    m.attach("98138pz1", to=face.stud[4], by=("tube", 0), color="black")

    # --- eggs on the grass, flower on the front of the base ---
    m.attach("30367b", to=grass.stud.near((10, 0, 50)), by=("hole", 0), color="medium azure")
    m.attach("30367b", to=grass.stud.near((50, 0, 30)), by=("hole", 0), color="dark turquoise")
    stem = m.attach("32607", to=base.stud.near((-30, 0, 50)), by=("tube", 0), color="bright green")
    m.attach("24947", to=stem.open[0], by=("tube", 0), color="red")

    return m


if __name__ == "__main__":
    from brickagent import check, write
    model = build()
    check(model)
    write(model, "model.mpd")
