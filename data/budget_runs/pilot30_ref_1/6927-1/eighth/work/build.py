"""A compact four-wheel version of the classic space survey vehicle."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("space_survey_rover")
    quarter = spin(UP, 90)
    # Two longitudinal Technic rails carry the four wheel assemblies.
    rails = []
    for x in (-50, 50):
        rail = model.add("3895", color="black", pose=move(x, 0, 80) @ quarter)
        rails.append(rail)
        for z in (0, 180):
            pin = model.attach("3749", to=rail.socket.near((x, 10, z)),
                               by=("pin", 0),
                               orient=ID if x > 0 else spin(UP, 180),
                               color="light grey")
            rim = model.attach("3482", to=pin.axle[0], by=("cross", 0),
                               orient=quarter, slide=-1.25, color="light grey")
            model.attach("3483", to=rim.fixed[0], by=("fixed", 0),
                         color="rubber black")
    # This white cross-member locks both rails together and carries the cabin.
    floor = model.attach("3009", to=rails[0].open.near((-50, 0, 110)),
                         by=("hole", 0), orient=ID, color="white")
    walls = []
    for x in (-50, 50):
        walls.append(model.attach("4033", to=floor.stud.near((x, -24, 110)),
                                  by=("hole", 0), orient=quarter, color="blue"))
    roof = model.attach("3036", to=walls[0].open[0], by=("hole", 17),
                        orient=quarter, color="trans yellow")
    model.attach("4228", to=rails[0].open.near((-50, 0, -30)),
                 by=("hole", 0), orient=ID, color="trans dark blue")
    bracket = model.attach("3956", to=roof.stud.near((-10, -104, 70)),
                           by=("hole", 5), orient=ID, color="white")
    model.attach("3960", to=bracket.stud[0], by=("tube", 0),
                 color="light grey")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
