from brickagent import Assembly, ID, spin, UP, check, parts


def build():
    m = Assembly("pizza")
    base = m.add("3036", color="black")

    def bs(x, z):
        return base.stud.near((float(x), 0.0, float(z)))

    def st(p, x, y, z):
        return p.stud.near((float(x), float(y), float(z)))

    R = spin(UP, 90)
    F = spin(UP, 180)

    # --- ground-level red trim ---
    p0b = m.attach("3710", to=bs(-70, -50), by=("hole", 0), color="red")
    p0f = m.attach("3710", to=bs(-70, 10), by=("hole", 0), color="red")
    p0l = m.attach("3023b", to=bs(-70, -30), by=("hole", 0), orient=R, color="red")
    p0r = m.attach("3023b", to=bs(-10, -30), by=("hole", 0), orient=R, color="red")

    # --- ground floor walls ---
    b1b = m.attach("15533", to=st(p0b, -70, -8, -50), by=("hole", 0), color="medium nougat")
    f1a = m.attach("98283", to=st(p0f, -70, -8, 10), by=("hole", 0), color="medium nougat")
    m.attach("3005", to=st(p0f, -30, -8, 10), by=("hole", 0), color="trans clear")
    m.attach("3005", to=st(p0f, -10, -8, 10), by=("hole", 0), color="trans clear")
    l1 = m.attach("98283", to=st(p0l, -70, -8, -30), by=("hole", 0), orient=R, color="medium nougat")
    r1 = m.attach("98283", to=st(p0r, -10, -8, -30), by=("hole", 0), orient=R, color="medium nougat")

    # --- mid red band ---
    p2b = m.attach("3710", to=st(b1b, -70, -32, -50), by=("hole", 0), color="red")
    p2f = m.attach("3710", to=st(f1a, -70, -32, 10), by=("hole", 0), color="red")
    p2l1 = m.attach("3024", to=st(l1, -70, -32, -30), by=("hole", 0), color="red")
    p2l2 = m.attach("3024", to=st(l1, -70, -32, -10), by=("hole", 0), color="red")
    p2r1 = m.attach("3024", to=st(r1, -10, -32, -30), by=("hole", 0), color="red")
    p2r2 = m.attach("3024", to=st(r1, -10, -32, -10), by=("hole", 0), color="red")

    # --- upper floor walls ---
    b3b = m.attach("15533", to=st(p2b, -70, -40, -50), by=("hole", 0), color="medium nougat")
    f3a = m.attach("98283", to=st(p2f, -70, -40, 10), by=("hole", 0), color="medium nougat")
    sh = m.attach("11211", to=st(p2f, -10, -40, 10), by=("hole", 0), orient=F, color="red")
    l3 = m.attach("98283", to=st(p2l1, -70, -40, -30), by=("hole", 0), orient=R, color="medium nougat")
    r3 = m.attach("98283", to=st(p2r1, -10, -40, -30), by=("hole", 0), orient=R, color="medium nougat")

    # --- flat roof: one 1x4 plate per back three rows, two 1x1 tiles at the front ---
    m.attach("3710", to=st(b3b, -70, -64, -50), by=("hole", 0), orient=ID, color="light bluish grey")
    m.attach("3710", to=st(l3, -70, -64, -30), by=("hole", 0), orient=ID, color="light bluish grey")
    m.attach("3710", to=st(l3, -70, -64, -10), by=("hole", 0), orient=ID, color="light bluish grey")
    m.attach("3024", to=st(sh, -30, -64, 10), by=("hole", 0), color="light bluish grey")
    m.attach("3024", to=st(sh, -10, -64, 10), by=("hole", 0), color="light bluish grey")

    # --- striped awning on the left of the front top ---
    m.attach("11477", to=st(f3a, -70, -64, 10), by=("hole", 1), orient=ID, color="green")
    m.attach("11477", to=st(f3a, -50, -64, 10), by=("hole", 1), orient=ID, color="white")

    # --- round pizza sign on the front-right ---
    m.attach("4150p02", to=sh.open[0], by=("hole", 0), color="yellow")

    # --- plaza ---
    green = m.attach("3623", to=bs(30, -30), by=("hole", 0), color="green")
    m.attach("33291", to=st(green, 30, -8, -30), by=("tube", 0), color="bright green")
    m.attach("33291", to=st(green, 70, -8, -30), by=("tube", 0), color="bright green")
    t1 = m.attach("6141", to=bs(10, 30), by=("tube", 0), color="yellow")
    t2 = m.attach("6141", to=bs(50, 30), by=("tube", 0), color="yellow")
    m.attach("98138", to=t1.stud[0], by=("tube", 0), color="orange")
    m.attach("98138", to=t2.stud[0], by=("tube", 0), color="orange")
    pole = m.attach("64644", to=bs(30, 30), by=("tube", 0), color="black")
    m.attach("4740", to=pole.open[0], by=("tube", 0), color="red")
    return m


if __name__ == "__main__":
    model = build()
    print(len(parts(model)))
    check(model)
