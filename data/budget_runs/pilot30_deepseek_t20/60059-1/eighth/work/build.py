from brickagent import *


def wheel_stud(m, hole, yaw):
    wp = m.attach("4488", to=hole, by=("stud", 0),
                  orient=spin((0, 1, 0), yaw), color="black")
    rim = m.attach("6014a", to=wp.hinge[0], by=("hinge", 0),
                   color="light bluish grey")
    m.attach("87697", to=rim.fixed[0], by=("fixed", 0), color="rubber black")
    return wp


def hole_idx(stem, pt):
    a = Assembly("q")
    p = a.add(stem)
    return p.hole.near(pt).index


def build():
    inner = Assembly("truck")
    m = Assembly("truck_rot")
    ch = inner.add("3832", color="dark bluish grey")
    for x in (-60, 60):
        for z in (-10, 10):
            wheel_stud(inner, ch.hole.near((x, 8, z)), 90 if z < 0 else -90)

    cab = inner.attach("3032", to=ch.stud.near((50, 0, -10)),
                       by=("hole", hole_idx("3032", (0, 8, 0))), color="green")
    bed = inner.attach("87609", to=ch.stud.near((-70, 0, -10)),
                       by=("hole", hole_idx("87609", (0, 16, 0))), color="green")
    inner.attach("87544", to=cab.stud.near((70, -8, -30)),
                 by=("hole", hole_idx("87544", (10, 72, 0))), color="green")
    inner.attach("4176", to=cab.stud.near((110, -8, -10)),
                 by=("hole", hole_idx("4176", (-50, 48, -20))),
                 orient=spin((0, 1, 0), 270), color="trans clear")

    b = inner.attach("30387", to=bed.stud.near((-70, -8, 10)),
                     by=("hole", hole_idx("30387", (0, 24, 0))), color="yellow")
    a = inner.attach("30387", to=b.hinge[0], by=("hinge", 1), yaw=90, color="yellow")
    mast = inner.attach("3062b", to=a.stud[3], by=("tube", 0), color="black")
    bar = inner.attach("30374", to=mast.open[0], by=("post", 0), color="yellow")
    inner.attach("92220", to=bar.bar[0], by=("clip", 0),
                 yaw=-90, slide=0, flip=True, color="yellow")
    inner.attach("92220", to=bar.bar[0], by=("clip", 0),
                 yaw=-90, slide=20, flip=True, color="yellow")

    m.add(inner, pose=spin((0, 1, 0), 180))
    return m


if __name__ == "__main__":
    model = build()
    print("pieces", len(parts(model)), "components", len(connections(model).components),
          "clashes", clashes(model))
    print(check(model))
    view(model, "candidate.png")
