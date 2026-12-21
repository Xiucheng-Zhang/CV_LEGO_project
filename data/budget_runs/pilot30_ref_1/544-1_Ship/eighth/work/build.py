from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly("compact_ship")
    # A staggered yellow keel ties both long deck plates together.
    keel = [model.add("3001", color="yellow", pose=move(x, 0, 0))
            for x in (-80, 0, 80)]
    aft_deck = model.attach("3034", to=keel[0].stud[0],
                            by=("hole", 4), orient=ID, color="red")
    fore_deck = model.attach("3034", to=keel[2].stud[0],
                             by=("hole", 4), orient=ID, color="red")
    bow = model.attach("3001", to=aft_deck.stud[0],
                       by=("hole", 2), orient=ID, color="blue")
    winch = model.attach("3137c05", to=bow.stud[4],
                         by=("hole", 0), orient=spin(UP, 90), color="black")
    mast = model.attach("3004", to=winch.stud[0],
                        by=("hole", 0), orient=spin(UP, 90), color="yellow")
    # The longer third tier recreates the original mast crossbar.
    for stem, hole in (("3004", 0), ("3010", 1), ("3004", 0)):
        mast = model.attach(stem, to=mast.stud.near((-110, 0, -10)),
                            by=("hole", hole), orient=spin(UP, 90), color="yellow")
    cabin = model.attach("3001", to=fore_deck.stud[8],
                         by=("hole", 0), orient=ID, color="white")
    cabin = model.attach("3001", to=cabin.stud[0],
                         by=("hole", 0), orient=ID, color="white")
    model.attach("3001", to=cabin.stud[0],
                 by=("hole", 0), orient=ID, color="red")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
