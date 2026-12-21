from brickagent import ID, Assembly, UP, check, move, spin

X_AXIS = (1.0, 0.0, 0.0)


def cell(r, c):
    """Grid cell (row from top, column from left) -> local (x, z) of its stud."""
    return -110 + 20 * c, 30 - 20 * r


def panel():
    """The mosaic in its own frame: face toward -Y, top of picture toward +Z."""
    p = Assembly("panel")

    def put(part, color, x, z, rot=0, y=-8):
        return p.add(part, pose=move(x, y, z) @ spin(UP, rot), color=color)

    # --- back structure -------------------------------------------------
    base = [put("3029", "white", 0, z, y=0) for z in (0, -80, -160, -240)]
    put("2465", "white", -110, -120, 90, y=8)
    put("2465", "white", 110, -120, 90, y=8)
    put("6111", "white", 0, -270, y=8)

    # --- red background ---------------------------------------------------
    put("4477", "red", 0, 30)                      # top row
    put("3023b", "red", 0, 10)                     # gap between the dome corners
    for x in (-110, 110):                          # side strips
        put("63864", "red", x, 10, 90)             # rows 0-2
        put("63864", "red", x, -50, 90)            # rows 3-5
        put("3023b", "red", x, -100, 90)           # rows 6-7
        put("63864", "red", x, -190, 90)           # rows 10-12
    red_l = put("3031", "red", -60, -20)           # behind the dome corners
    red_r = put("3031", "red", 60, -20)

    # --- helmet -------------------------------------------------------------
    put("30565", "white", -60, -40, 180, y=-16)    # rounded dome, raised
    put("30565", "white", 60, -40, 90, y=-16)
    put("3795", "white", 0, -60, 90, y=-16)        # dome centre, rows 2-7
    put("3832", "white", 0, -100)                  # lower dome, rows 6-7

    # --- visor --------------------------------------------------------------
    for x in (-80, 0, 80):
        put("87079", "black", x, -140)             # band, rows 8-9
    put("65429", "black", -80, -200)               # cheeks
    put("65426", "black", 80, -200)
    put("6636", "black", 0, -210)                  # mouth

    return p, base


def stand(p, base, yaw=45, slide=0.0):
    feet = []
    spacer = p.attach("3795", to=base[0].hole.near((-50, 8, 10)), by=("stud", 0),
                      orient=ID, color="white")
    for x in (-30, 30):
        hp = p.attach("44301a", to=spacer.hole.near((x, 16, 30)),
                      by=("stud", 0), orient=spin(UP, -90), color="white")
        arm = p.attach("30553", to=hp.hinge[0], by=("hinge", 0), yaw=yaw, color="white")
        ax = p.attach("23948", to=arm.cross[0], by=("axle", 0), slide=slide,
                      color="light bluish grey")
        elbow = p.attach("25214", to=ax.axle[0], by=("cross", 0), slide=-101.5,
                         yaw=90 if x < 0 else 270, color="white")
        feet.append(elbow)
    p.attach("32062", to=feet[0].cross[1], by=("axle", 0), slide=-12, color="red")
    return feet


def build(yaw=45, slide=-100.0):
    model = Assembly("stormtrooper")
    p, base = panel()
    stand(p, base, yaw, slide)
    model.add(p, pose=spin(X_AXIS, 60))
    return model


if __name__ == "__main__":
    m = build()
    check(m)
