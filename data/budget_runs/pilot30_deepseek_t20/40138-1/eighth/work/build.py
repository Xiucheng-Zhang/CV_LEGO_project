from brickagent import Assembly, at, check, connections, view


def build():
    m = Assembly("Christmas Train")

    a = m.add("3031", color="red")                    # loco base  x -40..40
    b = m.add("3795", pose=at(x=5), color="red")      # tender    x  40..160
    c = m.add("3795", pose=at(x=11), color="red")     # mid car   x 160..280
    d = m.add("3031", pose=at(x=16), color="red")     # rear car  x 280..360

    # rounded green boiler housing and tender load
    m.attach("88930", to=a.stud.near((30, 0, 10)), by=("hole", 0), color="dark green")
    m.attach("88930", to=b.stud.near((130, 0, 10)), by=("hole", 0), color="dark green")

    # long lower skirt joins the middle and rear cars
    m.attach("3666", to=c.stud.near((270, 0, -10)), by=("hole", 2), color="red")

    # black wheels under the frame
    for x in (-30, 10):
        for z in (30, -30):
            m.attach("6141", to=a.hole.near((x, 8, z)), by=("stud", 0), color="black")
    for x in (310,):
        for z in (30, -30):
            m.attach("3024", to=d.hole.near((x, 8, z)), by=("stud", 0), color="black")

    # locomotive boiler + chimney
    boiler = m.attach("6143", to=a.stud.near((-30, 0, 10)), by=("hole", 0), color="red")
    m.attach("6141", to=boiler.stud[0], by=("tube", 0), color="pearl gold")
    m.attach("3062b", to=boiler.stud[1], by=("tube", 0), color="red")
    cab = m.attach("60592c01", to=a.stud.near((10, 0, -10)), by=("hole", 0), color="red")
    m.attach("15068", to=cab.open[0], by=("hole", 2), color="dark green")

    # candy stack between tender and passenger car
    pillar = m.attach("3062b", to=c.stud.near((230, 0, 10)), by=("tube", 0), color="white")
    ring1 = m.attach("6141", to=pillar.open[0], by=("tube", 0), color="pearl gold")
    ring2 = m.attach("6141", to=ring1.stud[0], by=("tube", 0), color="red")
    m.attach("98138p0d", to=ring2.stud[0], by=("tube", 0), color="white")

    # passenger car windows + curved roofs
    w1 = m.attach("60592c01", to=d.stud.near((290, 0, 10)), by=("hole", 0), color="red")
    w2 = m.attach("60592c01", to=d.stud.near((330, 0, 10)), by=("hole", 0), color="red")
    m.attach("15068", to=w1.open[0], by=("hole", 2), color="dark green")
    m.attach("15068", to=w2.open[0], by=("hole", 2), color="dark green")
    m.attach("3633", to=d.stud.near((350, 0, -30)), by=("hole", 0), color="pearl gold")

    return m


if __name__ == "__main__":
    m = build()
    check(m)
    assert len(connections(m).components) == 1
    view(m, "render.png")
