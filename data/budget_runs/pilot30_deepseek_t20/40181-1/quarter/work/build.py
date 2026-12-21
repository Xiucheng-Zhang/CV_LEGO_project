"""A smaller rebuild of the Bricktober pizza place.

The original is a two-storey tan shop: a striped awning over the storefront, a round
pizza sign on the front, a patio with a red umbrella, tables and bushes, and a grey
roof with a ladder.  This version keeps those landmarks but fits them into 27 pieces.
"""

from brickagent import Assembly, UP, spin, ID

TAN = "medium nougat"
GREY = "light bluish grey"
RED = "red"
WHITE = "white"
GREEN = "green"
BGREEN = "bright green"
BLACK = "black"
ORANGE = "orange"
DBG = "dark bluish grey"
YELLOW = "yellow"


def build():
    m = Assembly("model")
    base = m.add("3036", color=BLACK)

    def S(x, z):
        return base.stud.near((x, 0, z))

    # ---- patio floor: two 1x6 grey plates across the front rows
    p1 = m.attach("3666", to=S(-50, -50), by=("hole", 0), color=GREY)
    p2 = m.attach("3666", to=S(-50, -30), by=("hole", 0), color=GREY)

    # ---- ground-floor walls: 6 wide x 3 deep footprint (x -50..50, z 10..50)
    front = [m.attach("98283", to=S(x0, 10), by=("hole", 0), color=TAN) for x0 in (-50, -10, 30)]
    for x0 in (-30, 10):
        m.attach("98283", to=S(x0, 50), by=("hole", 0), color=TAN)
    left = m.attach("98283", to=S(-50, 30), by=("hole", 0), orient=spin(UP, 90), color=TAN)
    m.attach("98283", to=S(50, 30), by=("hole", 0), orient=spin(UP, 90), color=TAN)

    # ---- floor plate between the stories (over the back / interior)
    floor = m.attach("3795", to=left.stud.near((-50, -24, 50)), by=("hole", 1), orient=ID, color=GREY)

    # ---- striped awning: curved slopes on the storefront's top studs
    m.attach("11477", to=front[0].stud[0], by=("hole", 0), color=WHITE)
    m.attach("11477", to=front[0].stud[1], by=("hole", 0), color=GREEN)
    m.attach("11477", to=front[2].stud[0], by=("hole", 0), color=WHITE)
    m.attach("11477", to=front[2].stud[1], by=("hole", 0), color=RED)

    # ---- pizza sign centred on the storefront, facing the street
    holder = m.attach("11211", to=front[1].stud[0], by=("hole", 0), color=RED)
    m.attach("4150p02", to=holder.open[0], by=("hole", 1), color=YELLOW)

    # ---- upper storey (set back one stud) sitting on the floor plate
    upper = m.attach("15533", to=floor.stud.near((-50, -32, 30)), by=("hole", 0), orient=ID, color=TAN)
    m.attach("98283", to=floor.stud.near((30, -32, 30)), by=("hole", 0), color=TAN)
    m.attach("15533", to=floor.stud.near((-30, -32, 50)), by=("hole", 0), orient=ID, color=TAN)

    # ---- roof plate on the upper storey
    roof = m.attach("3795", to=upper.stud.near((-50, -56, 30)), by=("hole", 0), orient=ID, color=GREY)

    # ---- ladder on the roof
    m.attach("61409b", to=roof.stud.near((-10, -64, 30)), by=("hole", 2), orient=ID, color=DBG)

    # ---- patio: red umbrella, a table, and bushes
    umbrella = m.attach("64644", to=p1.stud.near((-50, -8, -50)), by=("tube", 0), color=BLACK)
    m.attach("4740", to=umbrella.open[0], by=("tube", 0), color=RED)
    m.attach("98138", to=p1.stud.near((-10, -8, -50)), by=("tube", 0), color=ORANGE)
    m.attach("33291", to=p2.stud.near((-50, -8, -30)), by=("tube", 0), color=BGREEN)
    m.attach("33291", to=p2.stud.near((50, -8, -30)), by=("tube", 0), color=BGREEN)

    return m


if __name__ == "__main__":
    import brickagent as b
    model = build()
    b.check(model)
    b.write(model, "model.mpd")
