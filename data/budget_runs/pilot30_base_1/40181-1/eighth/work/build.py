from brickagent import Assembly, ID, UP, spin, check


def build():
    """Fourteen-piece miniature of the Bricktober pizza restaurant."""
    model = Assembly("Pizza restaurant")
    base = model.add("3036", pose=spin(UP, 90), color="black")
    # Masonry sides and rear walls preserve the two-story building volume.
    left = model.attach("98283", to=base.stud.near((-50, 0, 10)),
                        by=("hole", 0), orient=spin(UP, 90), color="medium nougat")
    right = model.attach("98283", to=base.stud.near((50, 0, 10)),
                         by=("hole", 0), orient=spin(UP, 90), color="medium nougat")
    floor = model.attach("3795", to=left.stud.near((-50, -24, 10)),
                         by=("hole", 0), orient=ID, color="light bluish grey")
    upper_left = model.attach("98283", to=floor.stud[0], by=("hole", 0),
                              orient=spin(UP, 90), color="medium nougat")
    model.attach("98283", to=floor.stud[10], by=("hole", 0),
                 orient=spin(UP, 90), color="medium nougat")
    roof = model.attach("3795", to=upper_left.stud[0], by=("hole", 0),
                        orient=ID, color="light bluish grey")
    sign = model.attach("11211", to=roof.stud[2], by=("hole", 0),
                        orient=ID, color="red")
    model.attach("4150p02", to=sign.open[0], by=("hole", 2),
                 color="yellow")
    for stud, shade in ((2, "green"), (4, "white"), (6, "red")):
        model.attach("11477", to=floor.stud[stud], by=("hole", 0),
                     orient=ID, color=shade)
    model.attach("15533", to=base.stud.near((-30, 0, 30)),
                 by=("hole", 0), orient=ID, color="medium nougat")
    model.attach("15533", to=floor.stud[3], by=("hole", 0),
                 orient=ID, color="medium nougat")
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
