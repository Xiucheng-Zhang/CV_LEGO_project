from brickagent import Assembly, ID, UP, move, spin


def build():
    """A compact Toys R Us store, retaining the blue crown and yellow portal."""
    model = Assembly("Bricktober store")
    front = model.add("3030", pose=move(0, 0, -30), color="black")
    back = model.add("3030", pose=move(0, 0, 50), color="black")

    # Side walls bridge the two foundation plates.
    for x in (-50, 50):
        lower = model.attach(
            "3010", to=front.stud.near((x, 0, 0)), by=("hole", 0),
            orient=spin(UP, 90), color="white",
        )
        model.attach("3010", to=lower.stud[0], by=("hole", 0),
                     orient=spin(UP, 90), color="white")

    facade = model.attach("30414", to=back.stud.near((30, 0, 20)),
                          by=("hole", 0), orient=spin(UP, 180), color="blue")
    upper = model.attach("3001", to=facade.stud[3], by=("hole", 1),
                         orient=ID, color="blue")
    # The back wall is supported by the roof, leaving a recessed ground floor.
    model.add("3010", pose=move(0, -48, 60), color="white")
    crown = model.attach("30414", to=upper.stud[0], by=("hole", 0),
                         orient=ID, color="blue")
    model.attach("3069b", to=crown.open[1], by=("hole", 0),
                 orient=spin((1, 0, 0), 90), color="red")
    model.add("3001", pose=move(0, -72, 50), color="blue")
    for x in (-20, 20):
        model.add("87079", pose=move(x, -80, 30) @ spin(UP, 90), color="blue")

    for x in (-30, 30):
        model.attach("3005", to=front.stud.near((x, 0, -20)),
                     by=("hole", 0), orient=ID, color="yellow")
    model.add("2431", pose=move(0, -32, -20), color="yellow")
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
