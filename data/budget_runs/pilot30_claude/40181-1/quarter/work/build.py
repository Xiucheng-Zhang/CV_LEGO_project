from brickagent import Assembly, UP, move, spin, check

TAN = "medium nougat"
GREY = "light bluish grey"

ALONG_Z = spin(UP, 90)


def build():
    m = Assembly("pizza_place")

    def put(stem, color, x, y, z, rot=None):
        pose = move(x, y, z) if rot is None else move(x, y, z) @ rot
        return m.add(stem, pose=pose, color=color)

    # base plate 6x8 (x -80..40, z -90..70), top at y=0
    base = (put("3036", "black", -20, 0, -10, ALONG_Z))

    # ground floor walls (y -24..0)
    put("15533", TAN, -70, -24, 10, ALONG_Z)
    put("15533", TAN, 30, -24, 10, ALONG_Z)
    put("98283", TAN, -60, -24, 60)
    put("3005", "trans clear", -30, -24, 60)
    put("3005", "trans clear", -10, -24, 60)
    put("98283", TAN, 20, -24, 60)

    # grey floor band (y -32..-24)
    put("3795", GREY, -20, -32, 50)
    put("3795", GREY, -20, -32, 10)
    put("3666", GREY, -20, -32, -20)

    # upper floor walls (y -56..-32)
    for x in (-60, -20, 20):
        put("98283", TAN, x, -56, 60)
        put("98283", TAN, x, -56, 0)
    put("98283", TAN, -70, -56, 30, ALONG_Z)
    put("98283", TAN, 30, -56, 30, ALONG_Z)

    # roof (y -64..-56)
    put("3795", GREY, -20, -64, 30)

    # pizza sign on a side-stud brick above the front wall
    sign = put("11211", "red", -40, -80, 0)
    m.attach("4150p02", to=sign.open[0], by=("hole", 1), color="yellow")

    # tricolour awning over the storefront
    for x, c in ((-70, "green"), (-50, "white"), (-30, "red"), (-10, "green")):
        put("11477", c, x, -24, -30)

    # umbrella
    pole = m.attach("64644", to=base.stud.near((-50, 0, -70)), by=("tube", 0), color="black")
    m.attach("4740", to=pole.open[0], by=("tube", 0), color="red")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
