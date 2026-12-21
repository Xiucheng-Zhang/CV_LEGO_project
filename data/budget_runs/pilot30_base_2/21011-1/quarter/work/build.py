"""A compact Brandenburg Gate, rebuilt from the original set's inventory."""
from brickagent import Assembly, Pose, UP, move, spin


def build():
    model = Assembly("Brandenburg Gate reduced")

    def put(stem, x, y, z, color="tan", rotation=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, rotation))

    # Two pavement slabs tied together by the black foundation courses.
    for z in (-20, 20):
        put("2445", 0, 8, z, "black")
    for x in (-100, 100):
        put("3033", x, 0, 0, "dark bluish grey")
    put("4162p07", 0, -8, -50, "black")

    # Six piers and five passages. Round front shafts preserve the Doric
    # rhythm; tall bricks economically form the deeper rear half of each pier.
    for x in (-110, -70, -30, 30, 70, 110):
        for y in (-48, -96):
            put("3245a", x, y, 0, rotation=90)
        for y in (-24, -48, -72, -96):
            put("3062b", x, y, -30)

    # Full-depth entablature, recessed attic, and stepped cornice.
    for x in (-60, 60):
        for z in (-20, 20):
            put("3795", x, -104, z)
        put("2456", x, -128, 0)
    for z in (-30, 30):
        put("3460", 0, -112, z)
    for x in (-110, -90, -70, -50, 50, 70, 90, 110):
        put("3069b", x, -136, 0, "sand green", 90)
    put("3020", 0, -136, 0)

    # The two lower colonnaded pavilions with pitched copper roofs.
    for x in (-160, 160):
        for z in (-10, 10):
            put("30055", x, -48, z)
        roof = put("3020", x, -56, 0)
        for dx in (-30, -10, 10, 30):
            for z, angle in ((-10, 0), (10, 180)):
                model.attach("54200", to=roof.stud.near((x + dx, -56, z)),
                             by=("hole", 0), orient=spin(UP, angle),
                             color="sand green")

    # Retain the original tiny quadriga and chariot as a recognizable finial.
    for x in (-30, 30):
        put("6141", x, -144, -10, "light bluish grey")
    put("4623", 0, -144, -10, "light bluish grey", 180)
    # The chariot's cube is mounted sideways on the upstanding bar.
    model.add("4733", color="light bluish grey",
              pose=Pose((0, 0, -1, -1, 0, 0, 0, 1, 0), (0, -158, 2)))
    put("6141", 0, -176, 12, "light bluish grey", 90)
    model.add("6141", color="light bluish grey",
              pose=Pose((0, -1, 0, 0, 0, -1, 1, 0, 0), (18, -158, 12)))
    model.add("6141", color="light bluish grey",
              pose=Pose((0, 1, 0, 0, 0, 1, 1, 0, 0), (-18, -158, 12)))
    for x, angle in ((-10, 180), (10, 180), (-30, 165), (30, 195)):
        put("4599a", x, -168, -10, "light bluish grey", angle)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
