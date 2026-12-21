from brickagent import Assembly, UP, move, spin, check

TURN = spin(UP, 90)


def build():
    m = Assembly("ship")

    # Hull, yellow layer: two 2-wide rows along X
    for z in (-20, 20):
        for x in (-180, -100, -20, 60):
            m.add("3001", pose=move(x, -24, z), color="yellow")

    # Hull, red layer: 1-wide sides plus a full-width stern cap (held by the cabin windows)
    for z in (-30, 30):
        m.add("3010", pose=move(-220, -48, z), color="red")
        m.add("3008", pose=move(-100, -48, z), color="red")
        m.add("3009", pose=move(40, -48, z), color="red")
    m.add("3001", pose=move(120, -48, 0) @ TURN, color="red")

    # Blue bow deck tying the two sides
    m.add("3001", pose=move(-240, -72, 0) @ TURN, color="blue")

    # Mast with red cross arms
    for y in (-96, -120, -144, -168):
        m.add("3004", pose=move(-230, y, 0) @ TURN, color="yellow")
    m.add("3010", pose=move(-230, -192, 0) @ TURN, color="red")
    for y in (-216, -240):
        m.add("3004", pose=move(-230, y, 0) @ TURN, color="yellow")

    # Cabin: windows and red roof
    m.add("3853", pose=move(50, -120, 0) @ spin(UP, -90), color="white")
    m.add("3853", pose=move(100, -120, -30), color="white")
    m.add("3853", pose=move(100, -120, 30) @ spin(UP, 180), color="white")
    for z in (-20, 20):
        m.add("3034", pose=move(60, -128, z), color="red")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
