"""A ~30 piece tribute to the original yellow jet: yellow hull with a white cabin
top, a black nose cone, a trans-brown canopy, swept yellow wings with dark blue
stripes and white tips, and a swept fin with a red tip and twin exhausts."""

from brickagent import Assembly, move, spin, UP


def build():
    m = Assembly("Super Soarer")

    # --- fuselage -------------------------------------------------------------
    m.add("3832", color="yellow", pose=spin(UP, 90))                      # hull deck
    m.add("3795", color="white", pose=move(0, -8, -20) @ spin(UP, 90))    # cabin top

    # --- nose: grey plates with a black cone underneath ------------------------
    m.add("3020", color="light bluish grey", pose=move(0, -8, -120) @ spin(UP, 90))
    m.add("3020", color="light bluish grey", pose=move(0, 0, -160) @ spin(UP, 90))
    m.add("61409b", color="black", pose=move(-10, 0, -180))
    m.add("61409b", color="black", pose=move(10, 0, -180))
    m.add("44728", color="light bluish grey", pose=move(0, 8, -170))
    m.add("3942b", color="black", pose=move(0, 28, -232) @ spin((1, 0, 0), 90))

    # --- canopy --------------------------------------------------------------
    m.add("30602", color="trans brown", pose=move(0, -8, -20))
    m.add("30602", color="trans brown", pose=move(0, -8, 20) @ spin(UP, 180))

    # --- wings ----------------------------------------------------------------
    m.add("3710", color="white", pose=move(0, -8, 70))
    m.add("50304", color="yellow", pose=move(100, -16, 70) @ spin(UP, 90))
    m.add("50305", color="yellow", pose=move(-100, -16, 70) @ spin(UP, -90))
    m.add("4162", color="dark blue", pose=move(100, -24, 70))
    m.add("4162", color="dark blue", pose=move(-100, -24, 70))
    m.add("43722", color="white", pose=move(190, -24, 100) @ spin(UP, 90))
    m.add("43723", color="white", pose=move(-190, -24, 100) @ spin(UP, -90))

    # --- tail -----------------------------------------------------------------
    m.add("3020", color="light bluish grey", pose=move(0, -8, 120) @ spin(UP, 90))
    m.add("2419", color="yellow", pose=move(0, -16, 130))
    m.add("3794b", color="white", pose=move(0, -24, 130))
    m.add("2431", color="dark blue", pose=move(60, -24, 130))
    m.add("2431", color="dark blue", pose=move(-60, -24, 130))
    m.add("3040b", color="yellow", pose=move(0, -48, 130))
    m.add("3040b", color="yellow", pose=move(0, -72, 150))
    m.add("3005", color="yellow", pose=move(0, -96, 150))
    m.add("54200", color="trans red", pose=move(0, -96, 150))

    # --- exhausts -------------------------------------------------------------
    m.add("3023b", color="light bluish grey", pose=move(0, 0, 150))
    m.add("44728", color="light bluish grey", pose=move(0, 8, 150) @ spin(UP, 180))
    m.add("4589", color="trans orange", pose=move(10, 0, 130))
    m.add("4589", color="trans orange", pose=move(-10, 0, 130))
    return m


if __name__ == "__main__":
    from brickagent import check, write
    model = build()
    check(model)
    write(model, "model.mpd")
