from brickagent import Assembly, at, spin, UP, check, view


def build():
    """Reduced LEGO helicopter: fuselage, skids, main rotor and tail boom (10 pieces)."""
    m = Assembly("helicopter")

    # --- fuselage ---
    body = m.add("3001", color="red")                        # 2x4 brick

    # --- landing gear: two posts carrying two skids ---
    post_l = m.attach("3004", to=body.hole[2], by=("stud", 1), color="red")
    m.attach("3710", to=post_l.hole[1], by=("stud", 0), color="light grey")
    post_r = m.attach("3004", to=body.hole[5], by=("stud", 0), color="red")
    m.attach("3710", to=post_r.hole[0], by=("stud", 0), color="light grey")

    # --- rotor mast (two bricks) at the front of the cabin ---
    m.add("3004", color="red", pose=at(x=-1, y=-3, z=-0.5))
    m.add("3004", color="red", pose=at(x=-1, y=-6, z=-0.5))

    # --- long thin main rotor blade on top of the mast ---
    m.add("3460", color="red", pose=at(x=-1, y=-7, z=-0.5))

    # --- tail boom on the cabin roof, shifted back ---
    boom = m.add("3008", color="red", pose=at(x=4, y=-3, z=-0.5))

    # --- tail fin ---
    m.attach("3039", to=boom.stud[7], by=("hole", 0), color="red")

    return m


if __name__ == "__main__":
    model = build()
    print(check(model))
    view(model, "render.png", az=30, el=25)
