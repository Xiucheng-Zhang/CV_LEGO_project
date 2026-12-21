from brickagent import Assembly, UP, at, spin

Z = spin(UP, 90)


def build():
    m = Assembly("Super Soarer")
    m.add("3022", pose=at(z=-3) @ Z, color="black")
    m.add("3795", pose=at(z=1) @ Z, color="white")
    m.add("3034", pose=at(z=8) @ Z, color="light bluish grey")
    m.add("3034", pose=at(z=16) @ Z, color="light bluish grey")
    nose = m.add("3020", pose=at(z=-3, y=-1) @ Z, color="light bluish grey")
    m.add("3034", pose=at(z=4, y=-1) @ Z, color="black")
    mid = m.add("3832", pose=at(z=13, y=-1) @ Z, color="yellow")
    # wings
    right = m.attach("50304", to=mid.stud.near((10, -8, 240)), by=("hole", 8), orient=Z, color="yellow")
    m.add(right.mirror("x"), color="yellow")
    # canopy
    m.add("30602", pose=at(z=1, y=-1), color="trans brown")
    # nose
    m.attach("61409b", to=nose.stud.near((10, -8, -90)), by=("hole", 0), yaw=180, color="black")
    # dark blue leading edge strips
    lead = m.attach("41769", to=right.stud[0], by=("hole", 4), orient=Z, color="dark blue")
    m.add(lead.mirror("x"), color="dark blue")
    # white wing tips
    tip = m.attach("43722", to=right.stud[7], by=("hole", 3), orient=Z, color="white")
    m.add(tip.mirror("x"), color="white")
    # wing surface details
    grille = m.attach("2412b", to=right.stud.near((70, -16, 230)), by=("hole", 0), color="dark bluish grey")
    m.add(grille.mirror("x"), color="dark bluish grey")
    # tail fin
    fin = m.attach("3040b", to=mid.stud.near((10, -8, 350)), by=("hole", 0), color="yellow")
    fin2 = m.attach("3040b", to=fin.stud[0], by=("hole", 0), color="yellow")
    m.attach("54200", to=fin2.stud[0], by=("hole", 0), color="trans red")
    # exhaust
    eng = m.add("3941", pose=at(z=19, y=-3), color="dark bluish grey")
    m.attach("4589", to=eng.stud[0], by=("tube", 0), color="trans orange")
    return m


if __name__ == "__main__":
    from brickagent import check, view, connections, parts
    model = build()
    print("parts", len(parts(model)), "comps", len(connections(model).components))
    check(model)
    view(model, "preview.png", az=30, el=25)
    view(model, "preview2.png", az=210, el=25)
    view(model, "top.png", az=0, el=90)
