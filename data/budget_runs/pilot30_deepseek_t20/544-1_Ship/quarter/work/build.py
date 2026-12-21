from brickagent import Assembly, at, ID, spin, UP, check, parts, connections

def build():
    m = Assembly("ship")
    for x in (-2, 2, 6, 10, 14):
        m.add("3001", pose=at(x=x), color="blue")
    for x in (0, 4, 8, 12):
        m.add("3001", pose=at(x=x, y=-3), color="yellow")
    reds = {}
    for x in (0, 4, 8, 12):
        reds[x] = m.add("3001", pose=at(x=x, y=-6), color="red")

    mast = m.attach("3004", to=reds[0].stud[6], by=("hole", 0), orient=ID, color="yellow")
    for col in ("yellow", "yellow", "yellow", "yellow", "yellow", "red", "yellow"):
        mast = m.attach("3004", to=mast.stud[0], by=("hole", 0), orient=ID, color=col)

    m.attach("3137c05", to=reds[0].stud[1], by=("hole", 3), orient=spin(UP, 90), color="black")
    m.attach("3137c05", to=reds[0].stud[5], by=("hole", 3), orient=spin(UP, 90), color="black")

    cab = m.attach("3001", to=reds[12].stud[0], by=("hole", 0), orient=ID, color="white")
    cab2 = m.attach("3001", to=cab.stud[0], by=("hole", 0), orient=ID, color="white")
    roof = m.attach("3020", to=cab2.stud[0], by=("hole", 0), orient=ID, color="red")
    m.attach("3005", to=roof.stud[0], by=("hole", 0), orient=ID, color="blue")
    m.attach("3005", to=roof.stud[6], by=("hole", 0), orient=ID, color="blue")
    return m

if __name__ == "__main__":
    model = build()
    print("pieces", len(parts(model)))
    print("components", len(connections(model).components))
    check(model)
