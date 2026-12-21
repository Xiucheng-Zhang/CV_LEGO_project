"""A pared-down Toys R Us store: a blue box over a white base band, a red
sign bar, a yellow-framed entrance and trees on the plaza.  <= 34 pieces."""

from brickagent import Assembly, check, move


def build():
    model = Assembly("Toys R Us store")

    # ---- ground: two 4x10 plates meeting at the seam z = 0 -------------
    model.add("3030", color="black", pose=move(0, 0, -40))
    model.add("3030", color="black", pose=move(0, 0, 40))

    # ---- ground floor: white band --------------------------------------
    for z in (-10, 10, 30, 50):
        model.add("3010", color="white", pose=move(0, -24, z))

    # ---- first floor: blue facade, white flanks, blue back row ---------
    model.add("3001", color="blue", pose=move(0, -48, 40))          # back row
    model.add("3010", color="white", pose=move(0, -48, 10))         # flanks
    front = model.add("30414", color="blue", pose=move(0, -48, -10))  # side studs out

    # ---- roof: flat blue tiles -----------------------------------------
    model.add("87079", color="blue", pose=move(0, -56, 40))
    model.add("87079", color="blue", pose=move(0, -56, 0))

    # ---- entrance: yellow piers holding a red door ---------------------
    model.add("3005", color="yellow", pose=move(-30, -24, -30))
    model.add("3005", color="yellow", pose=move(30, -24, -30))
    model.add("3023b", color="red", pose=move(0, -8, -30))
    model.add("3069b", color="red", pose=move(0, -16, -30))

    # ---- red sign bar clipped onto the blue facade --------------------
    model.attach("32028", to=front.open[2], by=("hole", 1), color="red")

    # ---- plaza, lawn, trees -------------------------------------------
    model.add("3020", color="white", pose=move(0, -8, -60))
    model.add("3069b", color="tan", pose=move(0, -16, -70))
    for x in (-70, 70):
        model.add("3623", color="green", pose=move(x, -8, -70))
    for x in (-50, 50):
        plate = model.add("6141", color="reddish brown", pose=move(x, -8, -50))
        model.attach("59900", to=plate.stud[0], by=("tube", 0), color="green")

    return model


if __name__ == "__main__":
    m = build()
    print(check(m))
    m.write("model.mpd", check=True)
