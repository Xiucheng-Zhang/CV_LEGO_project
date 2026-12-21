from brickagent import Assembly, UP, check, move, spin


def build():
    model = Assembly("ship")
    R = spin(UP, 90)
    # hull: yellow keel layer under a longer red gunwale layer
    for x in (40, 120, 200):
        model.add("3001", pose=move(x, 0, 0), color="yellow")
    for x in (0, 80, 160, 240):
        model.add("3001", pose=move(x, -24, 0), color="red")
    # mast near the bow with a red crossbar
    model.add("3004", pose=move(30, -48, 0) @ R, color="yellow")
    model.add("3004", pose=move(30, -72, 0) @ R, color="yellow")
    model.add("3010", pose=move(30, -96, 0) @ R, color="red")
    model.add("3004", pose=move(30, -120, 0) @ R, color="yellow")
    # cabin at the stern
    model.add("3001", pose=move(240, -48, 0), color="white")
    model.add("3001", pose=move(240, -72, 0), color="white")
    model.add("3020", pose=move(240, -80, 0), color="red")
    return model


if __name__ == "__main__":
    m = build()
    check(m)
