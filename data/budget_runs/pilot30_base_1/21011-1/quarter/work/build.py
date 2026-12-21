"""A compact Brandenburg Gate, using only parts from the original set."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly("Brandenburg Gate — reduced")

    def put(part, x, y, z, color="tan", angle=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, angle))

    # Two paving slabs, joined across their seam by the nameplate and rear tile.
    for x in (-100, 100):
        put("3033", x, -8, 0, "dark bluish grey")

    put("4162p07", 0, -16, -50, "black")
    put("2431", 0, -16, 50, "light bluish grey")

    # Six round front columns and taller rear piers retain all five gateways.
    for x in (-110, -70, -30, 30, 70, 110):
        for level in range(4):
            put("3062b", x, -32 - 24 * level, -30)
        for level in range(2):
            put("3245a", x, -56 - 48 * level, 20, angle=90)

    # Broad entablature, projecting cornice, and recessed upper storey.
    for x in (-60, 60):
        for z in (-20, 20):
            put("3795", x, -112, z)
        put("2456", x, -136, 0)
    for z in (-30, 30):
        put("3460", 0, -120, z)
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        put("3069b", x, -144, 0, "sand green", 90)

    # Small open pavilions, capped with matching green pitched roofs.
    for x in (-160, 160):
        for z in (-30, 30):
            put("30055", x, -56, z)
        for z in (-20, 20):
            put("3020", x, -64, z)
        for dx in (-30, -10, 10, 30):
            put("54200", x + dx, -64, -10, "sand green")
            put("54200", x + dx, -64, 10, "sand green", 180)

    # The original chariot construction, with four stylised horses.
    put("4623", 0, -144, -10, "light bluish grey", 180)
    # Reuse the original orientation of the chariot's sideways core.
    core_pose = Pose(t=(0, -158, 2), rot=(0, 0, -1, -1, 0, 0, 0, 1, 0))
    model.add("4733", pose=core_pose, color="light bluish grey")
    put("6141", 0, -176, 12, "light bluish grey", 90)
    model.add("6141", color="light bluish grey",
              pose=Pose(t=(18, -158, 12), rot=(0, -1, 0, 0, 0, -1, 1, 0, 0)))
    model.add("6141", color="light bluish grey",
              pose=Pose(t=(-18, -158, 12), rot=(0, 1, 0, 0, 0, 1, 1, 0, 0)))
    for x in (-30, 30):
        put("6141", x, -144, -10, "light bluish grey")
    for x in (-30, -10, 10, 30):
        put("4599a", x, -168, -10, "light bluish grey",
            195 if x == -30 else 165 if x == 30 else 180)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
