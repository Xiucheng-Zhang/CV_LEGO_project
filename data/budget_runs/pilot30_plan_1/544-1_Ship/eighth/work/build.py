from brickagent import Assembly, ID, UP, at, spin


def build():
    model = Assembly("compact_working_ship")
    # The long deck carries the forward and middle lower hull sections.
    deck = model.add("3034", color="red", pose=at(x=-2))
    model.attach("3001", to=deck.hole[0], by=("stud", 0), orient=ID,
                 color="yellow")
    model.attach("3001", to=deck.hole[8], by=("stud", 0), orient=ID,
                 color="yellow")

    # Cabin bridges the seam at x=40 LDU, holding the aft deck and hull.
    cabin = model.attach("3001", to=deck.stud[14], by=("hole", 0),
                         orient=ID, color="white")
    aft = model.attach("3020", to=cabin.hole[2], by=("stud", 0),
                       orient=ID, color="red")
    model.attach("3001", to=aft.hole[0], by=("stud", 0),
                 orient=ID, color="yellow")
    glass = model.attach("3004", to=cabin.stud[2], by=("hole", 0),
                         orient=ID, color="trans clear")
    model.attach("3004", to=cabin.stud[3], by=("hole", 0),
                 orient=ID, color="trans clear")
    model.attach("3001", to=glass.stud[0], by=("hole", 2),
                 orient=ID, color="red")

    pedestal = model.attach("3003", to=deck.stud[0], by=("hole", 0),
                            orient=ID, color="blue")
    transverse = spin(UP, 90)
    machinery = model.attach("3137c05", to=pedestal.stud[0],
                             by=("hole", 0), orient=transverse, color="black")
    lower = model.attach("3004", to=machinery.stud[0], by=("hole", 0),
                         orient=transverse, color="yellow")
    arm = model.attach("3010", to=lower.stud[0], by=("hole", 1),
                       orient=transverse, color="yellow")
    model.attach("3004", to=arm.stud[1], by=("hole", 0),
                 orient=transverse, color="yellow")
    return model


if __name__ == "__main__":
    from brickagent import check
    ship = build()
    check(ship)
    ship.write("model.mpd")
