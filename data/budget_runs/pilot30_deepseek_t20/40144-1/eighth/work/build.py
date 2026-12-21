from brickagent import Assembly, move, spin, UP, at, check, view


def build():
    m = Assembly("store")

    # ---- Ground / base plate (dark) ----
    m.add("3030", color="black")

    # ---- White lower storefront level ----
    m.add("3010", pose=move(0, -24, -10), color="white")
    m.add("3010", pose=move(0, -24, 10), color="white")

    # ---- Big blue upper block (dominant mass) ----
    m.add("3001", pose=move(0, -48, 0), color="blue")
    front = m.add("30414", pose=move(0, -72, -10), color="blue")
    m.add("30414", pose=move(0, -72, 10) @ spin(UP, 180), color="blue")
    m.add("87079", pose=move(0, -80, 0), color="blue")      # flat blue roof

    # ---- Red sign bar across the upper front (SNOT) ----
    m.attach("3023b", to=front.open[0], by=("hole", 0), color="red")
    m.attach("3069b", to=front.open[2], by=("hole", 0), color="red")

    # ---- Yellow entrance portal with a red doorway ----
    m.add("3005", pose=move(-30, -24, -30), color="yellow")
    m.add("3005", pose=move(30, -24, -30), color="yellow")
    m.add("2431", pose=move(0, -32, -30), color="yellow")
    m.add("32028", pose=move(0, -8, -30), color="red")

    # ---- Trees ----
    m.add("3024", pose=move(-70, -8, -10), color="green")
    m.add("59900", pose=move(-70, -32, -10), color="green")
    m.add("3024", pose=move(70, -8, -10), color="green")
    m.add("59900", pose=move(70, -32, -10), color="green")

    return m


if __name__ == "__main__":
    model = build()
    print(check(model))
    model.write("model.mpd")
    view(model, "render.png")
