from brickagent import Assembly, UP, at, move, spin, check


def build():
    b = Assembly("theater")

    # ---------------- ground ----------------
    b.add("3036", color="black")

    # ---------------- building: 4 wide x 2 deep ----------------
    for x in (-20, 20):
        b.add("98283", pose=move(x, -24, 10), color="dark tan")     # front lower
    for x in (-20, 20):
        b.add("98283", pose=move(x, -24, -10), color="dark tan")    # back lower
    # marquee layer (white plates across the whole top of the ground floor)
    b.add("3710", pose=move(0, -32, 10), color="white")
    b.add("3710", pose=move(0, -32, -10), color="white")
    # upper floor
    for x in (-20, 20):
        b.add("3065", pose=move(x, -56, 10), color="trans clear")   # front upper (glass)
    for x in (-20, 20):
        b.add("98283", pose=move(x, -56, -10), color="dark tan")    # back upper

    # ---------------- roof (dark blue plates, studs up) ----------------
    roof_f = b.add("3710", pose=move(0, -64, 10), color="dark blue")
    b.add("3710", pose=move(0, -64, -10), color="dark blue")

    # ---------------- tower at the back ----------------
    b.add("3004", pose=move(0, -88, -10), color="medium blue")
    b.add("3004", pose=move(0, -112, -10), color="medium blue")
    b.add("2412b", pose=move(0, -120, -10), color="white")

    # ---------------- blade sign with bulbs (front of roof) ----------------
    blade1 = b.add("87087", pose=move(10, -88, 10) @ spin(UP, 180), color="white")
    blade2 = b.add("87087", pose=move(10, -112, 10) @ spin(UP, 180), color="white")
    b.attach("6141", to=blade1.open[0], by=("tube", 0), color="trans yellow")
    b.attach("6141", to=blade2.open[0], by=("tube", 0), color="trans yellow")
    b.attach("6141", to=blade2.stud[0], by=("tube", 0), color="trans yellow")

    # ---------------- spotlights on the roofline ----------------
    for x in (-30, 30):
        b.attach("4599b", to=roof_f.stud.near((x, -64, 10)), by=("tube", 0),
                 yaw=180, color="black")

    # ---------------- entrance row on the ground ----------------
    b.add("3069b", pose=move(0, -8, 50), color="red")
    for x in (-60, 60):
        b.add("3023b", pose=move(x, -8, 50), color="green")
    for x in (-30, 30):
        b.add("6141", pose=move(x, -8, 50), color="dark purple")
        b.add("33291", pose=move(x, -16, 50), color="bright green")

    # face the entrance the same way the original does
    m = Assembly("theater_root")
    m.add(b, pose=spin(UP, 180))
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd")
