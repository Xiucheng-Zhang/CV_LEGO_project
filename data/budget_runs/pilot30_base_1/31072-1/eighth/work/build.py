"""A fourteen-piece, open-wheel interpretation of Extreme Engines."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("Extreme Engines - compact racer")
    along = spin(UP, 90)
    front = model.add("3701", color="dark bluish grey",
                      pose=move(-10, 0, -60) @ along)
    bridge = model.attach("61678", to=front.open[3], by=("hole", 2),
                          orient=ID, color="dark azure")
    rear = model.attach("3701", to=bridge.hole[4], by=("open", 0),
                        orient=along, color="dark bluish grey")

    for support, socket in ((front, 0), (rear, 2)):
        axle = model.attach("44294", to=support.socket[socket],
                            by=("axle", 0), orient=ID, slide=10,
                            color="light bluish grey")
        for side in (-1, 1):
            rim = model.attach("55982", to=axle.axle[0],
                               by=("cross", 0),
                               orient=spin(UP, 90 * side),
                               slide=-50 * side, color="white")
            model.attach("89201", to=rim.fixed[0], by=("fixed", 0),
                         orient=spin(UP, 90 * side), color="rubber black")

    model.attach("93589", to=front.open[0], by=("hole", 7),
                 orient=ID, color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
