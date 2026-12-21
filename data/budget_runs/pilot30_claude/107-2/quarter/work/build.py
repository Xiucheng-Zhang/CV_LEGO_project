from brickagent import Assembly, ID, UP, move, spin, check

ALONG_Z = spin(UP, 90)


def wheels(model, holder):
    """Two rims on a wheel holder, each wrapped by a tyre at the rim's pose."""
    for i in (0, 1):
        rim = model.attach("4624", to=holder.hinge[i], by=("hinge", 0), color="light grey")
        model.add("4084", pose=rim.pose, color="black")


def build():
    m = Assembly("mail truck")

    # Levels (top faces, -Y up): wheel holders at 8, so tyre tops reach -12;
    # anything 4 studs wide over a wheel must sit at -16 or higher.
    # The truck points toward -Z.

    # --- tractor ---
    front = m.add("4600", pose=move(0, 8, -50), color="light grey")
    wheels(m, front)
    m.add("3034", pose=move(0, 0, -10) @ ALONG_Z, color="black")      # frame / front bumper
    m.add("3034", pose=move(0, -8, 10) @ ALONG_Z, color="black")     # raised frame
    m.add("3788", pose=move(0, -24, -50), color="red")                # wheel arches
    m.add("3010", pose=move(0, -48, -60), color="red")                # hood
    m.add("3010", pose=move(0, -48, -40), color="red")
    m.add("3032", pose=move(0, -16, 30) @ ALONG_Z, color="red")       # cab floor, carries trailer
    m.add("3823", pose=move(0, -64, 0), color="trans clear")          # windscreen
    holder = m.add("4214", pose=move(0, -64, 40), color="white")
    m.attach("4213", to=holder.hinge[0], by=("hinge", 0), orient=ID, color="white")

    # --- trailer ---
    rear = m.add("4600", pose=move(0, 8, 270), color="light grey")
    wheels(m, rear)
    m.add("3001p0d", pose=move(0, -16, 270) @ ALONG_Z, color="white")  # bogie riser
    m.add("3029", pose=move(0, -24, 190) @ ALONG_Z, color="white")    # floor
    for k in range(3):
        y = -24 - 24 * (k + 1)
        layout = (("3008", 150), ("3009", 290)) if k % 2 == 0 else (("3009", 130), ("3008", 270))
        for x in (-30, 30):
            for part, z in layout:
                m.add(part, pose=move(x, y, z) @ ALONG_Z, color="white")
    m.add("3029", pose=move(0, -104, 230) @ ALONG_Z, color="white")   # roof
    return m


if __name__ == "__main__":
    model = build()
    check(model)
