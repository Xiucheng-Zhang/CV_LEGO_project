from brickagent import Assembly, UP, check, move, spin

R = spin(UP, 90)
GREY, TAN, WHITE = "light bluish grey", "tan", "white"


def build():
    m = Assembly("town hall")
    m.add("3036", pose=move(-10, 0, -20) @ R, color="black")
    # ground floor: grey back and sides, white colonnade in front
    for x in (-40, 20):
        m.add("3622", pose=move(x, -24, 50), color=GREY)
    for x in (-60, 40):
        m.add("32000", pose=move(x, -24, 20) @ R, color=GREY)
    m.add("15332", pose=move(-10, -48, 10), color=WHITE)
    # second floor: tan back corners (centre left open as a window bay)
    for x in (-50, 30):
        m.add("3004", pose=move(x, -48, 50), color=TAN)
    # white band
    for x in (-40, 20):
        m.add("3021", pose=move(x, -56, 40), color=WHITE)
    # third floor: full tan back wall
    for x in (-50, 30):
        m.add("3004", pose=move(x, -80, 50), color=TAN)
    m.add("3003", pose=move(-10, -80, 40), color=TAN)
    # clock tower
    m.add("3003", pose=move(-10, -104, 40), color=TAN)
    clock_brick = m.add("11211", pose=move(-10, -128, 30), color=TAN)
    for x in (-20, 0):
        m.add("3005", pose=move(x, -128, 50), color=TAN)
    m.add("30367b", pose=move(-10, -152, 40), color=GREY)
    m.attach("4150p03", to=clock_brick.open[0], by=("hole", 1), color=WHITE)
    return m


if __name__ == "__main__":
    check(build())
