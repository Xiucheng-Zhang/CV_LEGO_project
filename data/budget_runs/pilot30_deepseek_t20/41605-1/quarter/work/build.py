from brickagent import Assembly, at, move, spin, UP, ID, check, connections, measure

L = "medium lavender"
G = "light bluish grey"
D = "dark blue"


def build():
    m = Assembly("thanos")
    base = m.add("3958", color="black")
    tf = m.attach("3710", to=base.stud.near((-20, 0, -10)), by=("hole", 0), color=D)
    tb = m.attach("3710", to=base.stud.near((-20, 0, 10)), by=("hole", 0), color=D)
    cf = m.attach("3010py0", to=tf.stud[1], by=("hole", 1), color=D)
    cb = m.attach("3010", to=tb.stud[1], by=("hole", 1), color=D)
    # head core ring
    m.add("22885", pose=move(0, -72, -10), color=G)
    m.add("22885", pose=move(0, -72, 10) @ spin(UP, 180), color=G)
    m.add("22885", pose=move(30, -72, 0) @ spin(UP, 90), color=G)
    m.add("22885", pose=move(-30, -72, 0) @ spin(UP, -90), color=G)
    # head walls
    fw = m.add("3020", pose=move(0, -52, -28) @ spin((1.0, 0, 0), 90), color=L)
    m.add("3020", pose=move(0, -52, 28) @ spin((1.0, 0, 0), -90), color=L)
    m.add("3020", pose=move(48, -52, 0) @ spin(UP, 90) @ spin((1.0, 0, 0), 90), color=L)
    m.add("3020", pose=move(-48, -52, 0) @ spin(UP, -90) @ spin((1.0, 0, 0), 90), color=L)
    # head top
    m.add("3020", pose=move(0, -80, 0), color=L)
    # eyes + mouth
    m.attach("98138pz0", to=fw.stud.near((-10, -62, -28)), color="black")
    m.attach("98138pz0", to=fw.stud.near((10, -62, -28)), color="black")
    m.attach("2431pzi", to=fw.stud.near((-30, -42, -28)), by=("hole", 0), color=L)
    # gauntlet / arm
    g1 = m.attach("3022", to=base.stud.near((50, 0, 0)), by=("hole", 0), color="pearl gold")
    a1 = m.attach("3024", to=g1.stud[0], color="pearl gold")
    a2 = m.attach("3024", to=g1.stud[1], color="pearl gold")
    m.attach("3069bpzj", to=a1.stud[0], by=("hole", 0), color="pearl gold")
    return m


if __name__ == "__main__":
    m = build()
    check(m)
    print("components", len(connections(m).components))
