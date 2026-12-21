"""A 26-piece repair truck retaining its cab, wheels and bucket arm."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("Compact repair truck")
    turn = spin(UP, 90)
    chassis = model.add("2445", pose=turn, color="dark bluish grey")

    # Wheel carriers sit beneath the narrow chassis.
    for x in (-20, 20):
        for z in (-80, 80):
            carrier = model.attach(
                "4488", to=chassis.hole.near((x - 10 if x > 0 else x + 10, 8, z - 10 if x > 0 else z + 10)),
                by=("stud", 0), orient=ID if x > 0 else spin(UP, 180), color="black")
            rim = model.attach("6014a", to=carrier.hinge[0], by=("hinge", 0), color="light bluish grey")
            model.attach("6015", to=rim.fixed[0], by=("fixed", 0), color="rubber black")

    # One brick replaces the many small spacers beneath the broad deck.
    spacer = model.attach("3002", to=chassis.stud.near((-10, 0, -110)), by=("hole", 1), orient=turn, color="light bluish grey")
    deck = model.attach("3033", to=spacer.stud.near((10, -24, -90)), by=("hole", 2), orient=turn, color="dark bluish grey")

    hoods = []
    for x in (-40, 0, 40):
        hoods.append(model.attach("3039", to=deck.stud.near((x - 10, -32, -90)), by=("hole", 1), orient=ID, color="yellow"))
    glass = model.attach("4176", to=hoods[0].stud[0], by=("hole", 0), orient=ID, color="trans brown")
    sill = model.attach("52501", to=deck.stud.near((30, -32, -10)), by=("hole", 0), orient=turn, color="yellow")
    for x in (-50, 50):
        model.attach("3245a", to=sill.open.near((x, -56, -10)), by=("hole", 1), orient=turn, color="yellow")
    model.attach("52031", to=glass.open[1], by=("hole", 7), orient=ID, color="yellow")

    # Keep both articulated boom segments and the original white basket.
    boom = model.attach("30388", to=deck.stud.near((30, -32, 30)), by=("hole", 0), orient=turn, color="light bluish grey")
    elbow = model.attach("30386", to=boom.hinge[0], by=("hinge", 1), orient=spin((1, 0, 0), -45) @ turn, color="light bluish grey")
    model.attach("51858", to=elbow.hinge[0], by=("hinge", 0), orient=spin(UP, 180), color="white")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
