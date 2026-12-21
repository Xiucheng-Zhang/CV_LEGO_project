from brickagent import Assembly, ID, UP, move, spin, check


def _top(part, n):
    return min((part.stud[i] for i in range(n)), key=lambda s: s.at[1])


def build():
    m = Assembly("ship")
    R = spin(UP, 90)
    # hull keel: blue at the bow, yellow along the rest (long, narrow)
    keel = [m.add("3001", color=c, pose=move(x, 0, 0))
            for x, c in ((-80, "blue"), (0, "yellow"), (80, "yellow"))]
    # red gunwale/deck plates on top (red hull + stripe)
    aft = m.attach("3034", to=keel[0].stud[0], by=("hole", 4), orient=ID, color="red")
    fore = m.attach("3034", to=keel[2].stud[0], by=("hole", 4), orient=ID, color="red")
    # blue pointed bow at the front
    bow = m.attach("3001", to=aft.stud[0], by=("hole", 2), orient=ID, color="blue")
    # four black wheels, below the mast
    winch = m.attach("3137c05", to=bow.stud[4], by=("hole", 0), orient=R, color="black")
    # yellow mast rising from the winch, with a red crossbar at the top
    mast = m.attach("3004", to=winch.stud[0], by=("hole", 0), orient=R, color="yellow")
    for stem in ("3004", "3004"):
        mast = m.attach(stem, to=_top(mast, 2), by=("hole", 0), orient=R, color="yellow")
    m.attach("3004", to=_top(mast, 2), by=("hole", 1), orient=ID, color="red")
    # white cabin with a large window and a red roof, at the stern
    cabin = m.attach("3853", to=fore.stud[8], by=("hole", 0), orient=ID, color="white")
    m.attach("3020", to=cabin.stud[0], by=("hole", 0), orient=ID, color="red")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
