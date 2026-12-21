"""Compact rebuild of the Bricktober bakery (206 -> <=52 pieces)."""

from brickagent import Assembly, at, spin, UP, ID, check, parts, connections


def _idx(stem, kind, x, y, z):
    """Index of the `kind` connector nearest a part-local point."""
    scratch = Assembly("scratch")
    p = scratch.add(stem)
    return int(getattr(p, kind).near((x, y, z)).address.split("[")[1].rstrip("]"))


def build():
    m = Assembly("bakery")
    g = m.add("3035", color="black")

    def gs(x, z):
        return g.stud[_idx("3035", "stud", x, 0, z)]

    # ================= building (back row, z=-30) =================
    # dark-blue base band (8 studs)
    db0 = m.attach("3710", to=gs(-70, -30), by=("hole", 0), color="dark blue")
    db1 = m.attach("3710", to=gs(10, -30), by=("hole", 0), color="dark blue")

    # sand-green shopfront (8 studs)
    sf0 = m.attach("98283", to=db0.stud[0], by=("hole", 0), color="sand green")
    sf1 = m.attach("98283", to=db0.stud[2], by=("hole", 0), color="sand green")
    sf2 = m.attach("98283", to=db1.stud[0], by=("hole", 0), color="sand green")
    sf3 = m.attach("3005", to=db1.stud[2], by=("hole", 0), color="sand green")
    sf4 = m.attach("3005", to=db1.stud[3], by=("hole", 0), color="sand green")

    # white floor slab (2x8), overhanging one stud to the front
    slab = m.attach("3034", to=sf0.stud[0],
                    by=("hole", _idx("3034", "hole", -70, 8, -10)), color="white")

    # ---- storey 1 ----
    w1a = m.attach("3710", to=slab.stud[_idx("3034", "stud", -70, 0, -10)],
                   by=("hole", 0), color="white")
    w1b = m.attach("3710", to=slab.stud[_idx("3034", "stud", 10, 0, -10)],
                   by=("hole", 0), color="white")
    c1 = [m.attach("4216", to=w1a.stud[i], by=("hole", 0), color="sand blue")
          for i in (0, 2)]
    c1 += [m.attach("4216", to=w1b.stud[i], by=("hole", 0), color="sand blue")
           for i in (0, 2)]

    # ---- storey 2 ----
    w2a = m.attach("3710", to=c1[0].stud[0], by=("hole", 0), color="white")
    w2b = m.attach("3710", to=c1[2].stud[0], by=("hole", 0), color="white")
    c2 = [m.attach("4216", to=w2a.stud[i], by=("hole", 0), color="sand blue")
          for i in (0, 2)]
    c2 += [m.attach("4216", to=w2b.stud[i], by=("hole", 0), color="sand blue")
           for i in (0, 2)]

    # ---- roof deck (2x8 white) ----
    top = m.attach("3034", to=c2[0].stud[0],
                   by=("hole", _idx("3034", "hole", -70, 8, -10)), color="white")

    # ---- roof: slopes across the front edge, descending forward ----
    for x in (-70, -50, -30, -10, 10, 30, 50, 70):
        m.attach("85984", to=top.stud[_idx("3034", "stud", x, 0, -10)],
                 by=("hole", 0), yaw=90, color="black")

    # ================= street scene =================
    # grass strip right in front of the shopfront
    grass = m.attach("3460", to=gs(-70, -10), by=("hole", 0), color="green")

    def grs(x):
        return grass.stud[_idx("3460", "stud", x, 0, 0)]

    # small sidewalk items along the shopfront (z=-10)
    m.attach("15470", to=grs(-70), by=("tube", 0), color="bright pink")
    m.attach("98138", to=grs(-50), by=("tube", 0), color="dark red")
    m.attach("15470", to=grs(-30), by=("tube", 0), color="bright pink")
    m.attach("6141", to=grs(-10), by=("tube", 0), color="light bluish grey")
    m.attach("59900", to=grs(10), by=("tube", 0), color="green")
    m.attach("6141", to=grs(30), by=("tube", 0), color="light bluish grey")
    m.attach("98138", to=grs(50), by=("tube", 0), color="dark red")
    m.attach("15470", to=grs(70), by=("tube", 0), color="reddish brown")

    # bigger items on the pavement row (z=+10)
    m.attach("64644", to=gs(-70, 10), by=("tube", 0), color="black")

    return m


if __name__ == "__main__":
    m = build()
    check(m)
    print("pieces:", len(parts(m)))
    print("components:", len(connections(m).components))
