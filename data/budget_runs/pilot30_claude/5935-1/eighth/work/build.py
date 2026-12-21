from brickagent import Assembly, UP, ID, move, spin, check

R180 = spin(UP, 180)
ALONG_Z = spin(UP, 90)


def build():
    m = Assembly("seaplane")
    # hull bottom
    m.add("3032", pose=move(0, 0, 0) @ R180, color="black")
    m.add("50303", pose=move(0, 0, 110) @ R180, color="black")
    m.add("50303", pose=move(0, 0, -110), color="black")
    # white hull band
    m.add("2626", pose=move(0, -24, -140), color="white")
    m.add("2626", pose=move(0, -24, 140) @ R180, color="white")
    m.add("3008", pose=move(-50, -24, 0) @ ALONG_Z, color="white")
    m.add("3008", pose=move(50, -24, 0) @ ALONG_Z, color="white")
    # red side plates
    for x in (-40, 40):
        for z in (-60, 60):
            m.add("3795", pose=move(x, -32, z) @ ALONG_Z, color="red")
    # nose wedges
    m.add("6564", pose=move(-20, -48, -170), color="red")
    m.add("6565", pose=move(20, -48, -170), color="red")
    # cockpit and upper fuselage
    m.add("2437", pose=move(0, -64, -90), color="trans brown")
    m.add("32083", pose=move(0, -56, 0), color="light grey")
    # main wings
    wl = m.add("30355", pose=move(-160, -40, 0) @ spin(UP, 90), color="light grey")
    wr = m.add("30356", pose=move(160, -40, 0) @ spin(UP, -90), color="light grey")
    # engines
    for w, x in ((wl, -160), (wr, 160)):
        st = w.stud.near((x, -40, -50))
        eng = m.attach("4733", to=st, by=("hole", 0), orient=ID, color="light grey")
        m.attach("30332", to=eng.open[2], by=("hole", 0), yaw=0, color="brown")
    # tail
    m.add("2413", pose=move(-90, -32, 160) @ spin(UP, -90), color="light grey")
    m.add("2413", pose=move(90, -32, 160) @ spin(UP, 90), color="light grey")
    m.add("6239", pose=move(0, -40, 170), color="black")
    return m


if __name__ == "__main__":
    model = build()
    check(model)
