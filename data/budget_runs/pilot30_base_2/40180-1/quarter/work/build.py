"""A 34-piece miniature Bricktober theater."""
from brickagent import Assembly, ID, UP, connectors, move, spin


def build():
    model = Assembly("Bricktober theater — compact")
    along_z = spin(UP, 90)
    base = model.add("3036", color="black", pose=along_z)

    def seat(stem, color, xyz, support, orient=ID, hole=0):
        """Seat a specified underside hole on the supporting stud grid."""
        point = (move(*xyz) @ orient)(connectors(stem, "hole")[hole].at)
        target = support.stud.near(point)
        assert max(abs(a-b) for a, b in zip(target.at, point)) < 1e-5
        return model.attach(stem, color=color, to=target,
                            by=("hole", hole), orient=orient)

    # Four columns leave a recessed entrance and glazed ground-floor sides.
    front = {}
    rear = {}
    for x in (-30, 30):
        front[x] = seat("3065", "trans clear", (-20 if x < 0 else 20, -24, -10), base)
        rear[x] = seat("3065", "trans clear", (x, -24, 40), base, along_z)

    # Masonry side and rear walls, with dark blue trim on the long sides.
    middle_front = {}
    middle_back = {}
    side_trim = {}
    for x in (-20, 20):
        side = -30 if x < 0 else 30
        middle_front[x] = seat("4070", "tan", (side, -48, -10),
                               front[side], hole=1)
        middle_back[x] = seat("98283", "dark tan", (x, -48, 50),
                              rear[side], hole=0 if x < 0 else 1)
    for x in (-30, 30):
        wall = seat("98283", "dark tan", (x, -48, 20), rear[x], along_z, hole=1)
        side_trim[x] = seat("3710", "dark blue", (x, -56, 20),
                            wall, along_z, hole=1)

    # White horizontal entrance marquee above the glazed doors.
    model.attach("3710", color="white", to=middle_front[-20].open[0],
                 by=("hole", 0), orient=spin((1, 0, 0), 90))

    # Upper windows and tan front/rear parapets.
    upper_front = {}
    upper_back = {}
    for x in (-20, 20):
        side = -30 if x < 0 else 30
        upper_front[x] = seat("98283", "dark tan", (x, -80, -10),
                              side_trim[side], hole=0 if x < 0 else 1)
        upper_back[x] = seat("98283", "dark tan", (x, -80, 50),
                             side_trim[side], hole=0 if x < 0 else 1)
    for x in (-30, 30):
        seat("3065", "trans clear", (x, -80, 20), side_trim[x], along_z)
    for x in (-20, 20):
        seat("87079", "dark blue", (x, -88, 40), upper_back[x],
             along_z, hole=4)

    # The vertical four-bulb sign is carried by a single side-stud brick.
    spine = seat("3004", "medium blue", (0, -104, -10), upper_front[-20])
    tower = seat("87087", "white", (-10, -128, -10), spine)
    sign = model.attach("3710", color="white", to=tower.open[0],
                        by=("hole", 1), orient=spin((1, 1, 1), 120))
    for i in range(4):
        model.attach("6141", color="trans yellow", to=sign.stud[i],
                     by=("tube", 0))
    model.attach("6091", color="white", to=tower.stud[0],
                 by=("hole", 1), orient=ID)

    # Paved forecourt, a red carpet, and two green planters.
    paving = seat("3020", "light bluish grey", (0, -8, -60), base)
    seat("3069b", "red", (0, -16, -70), paving)
    for x in (-30, 30):
        model.attach("33291", color="bright green",
                     to=paving.stud.near((x, -8, -70)),
                     by=("tube", 0), orient=spin(UP, 45))
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
