from brickagent import Assembly, check, measure, connections


def build():
    m = Assembly("model")
    base = m.add("3033", color="black")

    def bstud(x, z):
        return base.stud.near((x, 0, z))

    tower_pos = [(-10, 10), (10, 10), (-10, 30), (10, 30)]
    annex_pos = [(x, z) for x in (-30, -10, 10, 30) for z in (-10, -30)]
    annex_cap = [(-30, -10), (10, -10), (-30, -30), (10, -30)]

    top = {}

    def rb(pos, ref, color="tan"):
        occ = m.attach("3062b", to=ref, by=("tube", 0), color=color)
        top[pos] = occ
        return occ

    # ground layer (tower + annex)
    for p in tower_pos + annex_pos:
        rb(p, bstud(*p))

    # tower shaft: 7 layers total
    for _ in range(6):
        for p in tower_pos:
            rb(p, top[p].open[0])

    # annex: 3 layers total
    for _ in range(2):
        for p in annex_pos:
            rb(p, top[p].open[0])

    # 4th annex layer: 1x2 bricks form the roofline with corner pinnacles
    for p in annex_cap:
        occ = m.attach("3004", to=top[p].open[0], by=("hole", 0), color="tan")
        m.attach("3070b", to=occ.stud.near((p[0] + 20, 0, p[1])),
                 by=("hole", 0), color="dark bluish grey")
        m.attach("59900", to=occ.stud.near((p[0], 0, p[1])),
                 by=("tube", 0), color="tan")

    # clock section: 4 side-stud bricks at the tower top, studs facing outward
    clock = {}
    for p, yaw in zip(tower_pos, (0, 270, 90, 180)):
        clock[p] = m.attach("87087", to=top[p].open[0], by=("hole", 0),
                            yaw=yaw, color="white")
    for p in tower_pos:
        m.attach("4150p03", to=clock[p].open[0], by=("hole", 4), color="white")

    # upper lamp layer above the clocks so the cap clears the clock tiles
    lamp = {}
    for p in tower_pos:
        lamp[p] = m.attach("3062b", to=clock[p].stud[0], by=("tube", 0),
                           color="tan")

    # cap plate + spire
    cap = m.attach("3022", to=lamp[tower_pos[0]].open[0], by=("hole", 0),
                   color="tan")
    spire = m.attach("3688", to=cap.stud[0], by=("hole", 0),
                     color="dark bluish grey")
    m.attach("59900", to=spire.open[0], by=("tube", 0),
             color="dark bluish grey")

    # ---- base detail: grass patch, border tile, name tile ----
    for bx, bz in ((-90, -30), (50, -30)):
        m.attach("3021", to=bstud(bx, bz), by=("hole", 0), color="dark green")
    m.attach("4162", to=bstud(-90, 50), by=("hole", 0),
             color="light bluish grey")
    m.attach("4162p0g", to=bstud(-50, -50), by=("hole", 0), color="black")

    return m


if __name__ == "__main__":
    mm = build()
    print(measure(mm))
    check(mm, stability=False)
    print("components", len(connections(mm).components))
    mm.write("model.mpd")
