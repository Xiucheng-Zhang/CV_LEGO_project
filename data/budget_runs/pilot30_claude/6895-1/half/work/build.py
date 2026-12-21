from brickagent import Assembly, ID, UP, at, move, spin, check

R90 = spin(UP, 90)     # local +z -> world -x, local +x -> world +z
L90 = spin(UP, -90)    # local +z -> world +x
R180 = spin(UP, 180)


def box(pr=L90, pl=R90):
    """Rear police box, built studs-up in its own frame; the build turns it so
    this frame's up points forward (studs face the cab)."""
    b = Assembly("police_box")
    base = b.add("4854", color="blue")
    for sx, p, pp in ((1, "2362ap54", pr), (-1, "2362ap53", pl)):
        b.add("3004", pose=move(30*sx, -8, 0) @ R90, color="blue")
        b.add("3700", pose=move(30*sx, -32, 0) @ R90, color="black")
        b.add("3023b", pose=move(30*sx, -40, 0) @ R90, color="blue")
        b.add(p, pose=move(30*sx, -112, 0) @ pp, color="black")
    top = b.add("4857", pose=move(0, -120, 0) @ R180, color="blue")
    for x in (-30, -10, 10, 30):
        b.attach("3957a", to=base.open.near((x, 0, 30)), by=("tube", 0), color="trans red")
    for x in (-30, 30):
        b.attach("6141", to=top.stud.near((x, -124, 10)), by=("tube", 0), color="trans red")
    return b, top


def build():
    m = Assembly("spy_trak")

    # --- axles: 2x2 plates with pin hole, pins, big wheels (level 0) ---------
    for side, sx in (("L", -1), ("R", 1)):
        for end, z, col in (("F", -6, "black"), ("B", 6, "blue")):
            pose = at(x=4 * sx, y=1, z=z) @ (R180 if sx < 0 else ID)
            h = m.add("2444", pose=pose, color=col)
            m.add("3021", pose=move(70 * sx, 0, z * 20), color="black")   # riser
            p = m.attach("3673", to=h.socket[0], by=("pin", 0), color="light grey")
            m.attach("2515a", to=p.pin[1], by=("socket", 0), flip=True, slide=2, color="black")

    # --- level 1 (y -8..0) ----------------------------------------------------
    m.add("3034", pose=move(0, -8, -120), color="black")             # front beam
    m.add("3666", pose=move(-40, -8, 110), color="black")            # rear rails
    m.add("3666", pose=move(40, -8, 130), color="black")
    m.add("3795", pose=move(0, -8, -40) @ R90, color="black")       # spine
    m.add("3020", pose=move(0, -8, 60) @ R90, color="black")

    # --- level 2 (y -16..-8) --------------------------------------------------
    m.add("2419", pose=move(0, -16, -90) @ R180, color="blue")
    m.add("3031", pose=move(0, -16, 120), color="black")
    m.add("3032", pose=move(0, -16, 0), color="blue")

    # --- front body -----------------------------------------------------------
    m.add("3020", pose=move(0, -24, -80), color="black")
    m.add("3022", pose=move(20, -32, -80), color="black")
    m.add("3022", pose=move(-20, -32, -80), color="black")
    m.add("3039", pose=move(10, -56, -80) @ R90, color="black")
    m.add("3039", pose=move(-10, -56, -80) @ L90, color="black")
    m.add("3001", pose=move(0, -80, -80), color="blue")
    m.add("3037", pose=move(0, -104, -90) @ R180, color="blue")
    roof = m.add("4315", pose=move(0, -112, -90), color="black")
    m.attach("2507", to=roof.hinge[0], by=("hinge", 0), orient=ID, color="trans red")

    # --- nose -----------------------------------------------------------------
    br = m.add("4732", pose=move(0, -24, -180), color="black")
    m.add("3021", pose=move(0, -32, -250) @ R90, color="black")
    m.add("3021", pose=move(0, -40, -250) @ R90, color="black")
    m.add("4859", pose=move(0, -48, -240) @ R180, color="black")
    for x in (-10, 10):
        m.attach("73587p01", to=br.stud.near((x, 0, -210)), by=("tube", 0), color="black")

    # --- centre cab -----------------------------------------------------------
    m.add("3963", pose=move(50, -40, -10), color="black")
    m.add("3963", pose=move(-50, -40, -10), color="black")
    m.add("3700", pose=move(10, -40, 0) @ R90, color="black")
    m.add("3700", pose=move(-10, -40, 0) @ R90, color="black")
    m.add("3298p53", pose=move(10, -64, 0) @ R90, color="black")
    m.add("3298p53", pose=move(-10, -64, 0) @ L90, color="black")
    roofc = m.add("3020", pose=move(0, -72, 0), color="blue")
    m.add("3710", pose=move(0, -24, -30), color="black")
    m.add("3666", pose=move(0, -24, 30), color="black")
    hold = m.attach("4735", to=roofc.stud.near((30, -72, -10)), by=("tube", 0), yaw=270, color="black")
    m.attach("3962a", to=hold.clip[0], by=("bar", 0), color="black")

    # --- rear police box (built sideways, hinged onto the deck) ----------------
    m.add("3710", pose=move(0, -24, 90), color="black")
    m.add("3710", pose=move(0, -32, 90), color="black")
    hinge = m.add("4625", pose=move(0, -40, 90) @ R180, color="blue")
    b, top = box()
    m.attach(b, to=hinge.hinge[0], by=top.hinge[0], orient=spin((1, 0, 0), 90))
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd")
