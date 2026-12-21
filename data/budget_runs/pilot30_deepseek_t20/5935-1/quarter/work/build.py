from brickagent import Assembly, UP, at, spin, check, connections, view, parts, measure, clashes


def build():
    m = Assembly("seaplane")

    # --- hull: two white 6x6 boat bases, end to end ---
    front = m.add("2626", pose=at(z=-3), color="white")
    rear = m.add("2626", pose=at(z=3), color="white")

    # --- red deck plates over the centre section ---
    deck_c = m.attach("3795", to=front.stud[2], by=("hole", 2), color="red")
    deck_f = m.attach("3795", to=front.stud[7], by=("hole", 8), color="red")

    # --- grey fairing + red cabin block ---
    fair = m.attach("3037", to=deck_c.stud.near((-10, -8, 10)), by=("hole", 5), color="light grey")
    cab = m.attach("3039", to=fair.stud[0], by=("hole", 1), color="red")
    cab2 = m.attach("3004", to=cab.stud[0], by=("hole", 1), color="red")

    # --- cockpit windscreen at the front of the cabin ---
    screen = m.attach("2437", to=deck_f.stud.near((-10, -8, -30)), by=("hole", 0), color="trans brown")

    # --- big grey wings, attached on top of the cabin block ---
    wing_l = m.attach("30355", to=cab.stud[0], by=("hole", 36), orient=spin(UP, 90), color="light grey")
    wing_r = m.attach("30356", to=cab.stud[1], by=("hole", 32), orient=spin(UP, 90), color="light grey")

    # --- twin engines on the wings ---
    for wing, x in ((wing_l, -110), (wing_r, 110)):
        st = wing.stud.near((x, -68, 20))
        nac = m.attach("2743", to=st, by=("hole", 5), color="red")
        pin = m.attach("3673", to=nac.socket[0], by=("pin", 0), color="light grey")
        m.attach("30332", to=pin.pin[1], by=("socket", 0), yaw=0, color="brown")

    # --- white tail boom ---
    boom = m.attach("3008", to=rear.stud.near((-10, 0, 30)), by=("hole", 0), orient=spin(UP, 90), color="white")

    # --- tailplanes and fin ---
    tail_l = m.attach("2413", to=boom.stud.near((0, -32, 120)), by=("hole", 8), orient=spin(UP, 90), color="light grey")
    fin = m.attach("6239", to=boom.stud.near((0, -32, 60)), by=("hole", 2), color="black")

    return m


if __name__ == "__main__":
    m = build()
    print("parts", len(parts(m)), "components", len(connections(m).components))
    print("bounds", measure(m))
    print("clashes", clashes(m))
    try:
        check(m)
        print("CHECK OK")
    except Exception as e:
        print("CHECK FAIL", type(e).__name__, e)
    m.write("model.mpd")
