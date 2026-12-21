"""Redesigned set 6372-1 'Town House' (218 -> <=109 pieces).

Blue two-story house with a steep red gable roof and a tall red chimney,
a single-story flat-roofed wing, and a green lawn with a white garden table,
white chairs, a red/white umbrella, a yellow mailbox and flowers.
"""

from brickagent import Assembly, at, move, spin, UP, connections, parts, measure, color

X0, Z0 = -310.0, -150.0


def _X(c):
    return X0 + 20.0 * c


def _Z(r):
    return Z0 + 20.0 * r


def _tops(occ):
    out = []
    for attr in ("stud", "open"):
        try:
            out += list(getattr(occ, attr))
        except Exception:
            pass
    return out


def build():
    m = Assembly("Town House")
    bp = m.add("3857", color="green")

    top = {}
    for c in range(32):
        for r in range(16):
            top[(c, r, 0)] = bp.stud.near((_X(c), 0.0, _Z(r)))

    def reg(occ, k):
        for s in _tops(occ):
            x, y, z = s.at
            c = int(round((x - X0) / 20.0))
            r = int(round((z - Z0) / 20.0))
            top[(c, r, k)] = s
        return occ

    def put(part, c, r, k, col, yaw=0.0):
        occ = m.attach(part, to=top[(c, r, k - 1)], by=("hole", 0), color=col, yaw=yaw)
        reg(occ, k)
        return occ

    def tgt(c, r, k):
        return top[(c, r, k)]

    # ================= House shell (cols 9..14, rows 4..9), 5 layers ======
    # front wall row 4 : door (cols 9..12) + window column (cols 13..14)
    m.attach("3861c", to=tgt(9, 4, 0), by=("tube", 0), color="yellow", yaw=90)
    put("3081bc01", 13, 4, 2, "yellow")          # 2 wide, 2 tall
    for k in (3, 4, 5):
        put("3004", 13, 4, k, "blue")
    # back wall row 9 (cols 9..14)
    for k in range(1, 6):
        put("3009", 9, 9, k, "blue")
    # left wall col 9 (rows 5..8)
    for k in range(1, 6):
        o = m.attach("3010", to=tgt(9, 5, k - 1), by=("hole", 0), color="blue", yaw=-90)
        reg(o, k)
    # right wall col 14 (rows 5..8)
    for k in range(1, 6):
        o = m.attach("3010", to=tgt(14, 5, k - 1), by=("hole", 0), color="blue", yaw=-90)
        reg(o, k)

    # ================= Steep red gable roof ==============================
    m.attach("3297", to=tgt(9, 4, 5), by=("hole", 0), color="red")
    m.attach("3298", to=tgt(13, 4, 5), by=("hole", 0), color="red")
    m.attach("3297", to=tgt(12, 9, 5), by=("hole", 0), color="red", yaw=180)
    m.attach("3298", to=tgt(14, 9, 5), by=("hole", 0), color="red", yaw=180)

    # ================= Tall red chimney (in front of the house) ==========
    ch = m.attach("3004", to=bp.stud.near((_X(13), 0.0, _Z(2))), by=("hole", 0), color="red")
    for _ in range(5):
        ch = m.attach("3004", to=ch.stud[0], by=("hole", 0), color="red")
    m.attach("3062b", to=ch.stud[0], by=("tube", 0), color="black")

    # ================= Wing (cols 16..18, rows 5..7), 3 layers ==========
    for k in range(1, 4):
        put("3005", 16, 5, k, "blue")
        put("3081bc01", 17, 5, 2 if k <= 2 else 3, "yellow") if k <= 2 else None
        if k == 3:
            put("3004", 17, 5, 3, "blue")
        put("3005", 16, 6, k, "blue")
        put("3005", 18, 6, k, "blue")
        put("3622", 16, 7, k, "blue")
    m.attach("3031", to=tgt(16, 5, 3), by=("hole", 0), color="red")

    # ================= Garden ===========================================
    m.attach("3031", to=bp.stud.near((_X(22), 0.0, _Z(10))), by=("hole", 0), color="white")
    for c, r in ((20, 12), (24, 11), (23, 14)):
        m.attach("4079", to=bp.stud.near((_X(c), 0.0, _Z(r))), by=("tube", 0), color="white")
    pole = m.attach("3957a", to=bp.stud.near((_X(25), 0.0, _Z(13))), by=("tube", 0),
                    color="light grey")
    m.attach("3960p04", to=pole.bar[0], by=("cross", 0), color="white")
    box = m.attach("4345ap03", to=bp.stud.near((_X(5), 0.0, _Z(12))), by=("tube", 0),
                   color="yellow")
    m.attach("4346p03", to=box.hinge[0], by=("hinge", 0), color="yellow")
    for c, r in ((5, 6), (7, 6), (9, 6), (5, 9), (7, 9), (9, 9)):
        m.attach("3741a", to=bp.stud.near((_X(c), 0.0, _Z(r))), by=("tube", 0), color="green")

    return m


if __name__ == "__main__":
    from brickagent import check, clashes
    model = build()
    print("pieces:", len(parts(model)))
    print("components:", len(connections(model).components))
    check(model)
