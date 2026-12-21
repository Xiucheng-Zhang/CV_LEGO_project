from brickagent import Assembly, UP, check, move, spin


def wheel(model, stud, side, back):
    """2458 on a crossbar end stud, pin pointing outwards, rim and tyre on it.

    back: True puts the pin brick's second stud behind (+Z) the crossbar stud."""
    hole = 1 if (side > 0) != back else 0
    holder = model.attach("2458", to=stud, by=("hole", hole),
                          orient=spin(UP, 90 if side > 0 else -90), color="light bluish grey")
    rim = model.attach("55981", to=holder.pin[0], by=("socket", 0), color="light bluish grey")
    model.attach("30648", to=rim.fixed[0], by=("fixed", 0), color="rubber black")
    return holder


def build():
    model = Assembly("formula 1")
    model.add("3035", pose=move(0, 0, 0) @ spin(UP, 90), color="dark bluish grey")
    front = model.add("3666", pose=move(0, 0, -130), color="dark bluish grey")
    rear = model.add("3666", pose=move(0, 0, 110), color="dark bluish grey")
    model.add("3034", pose=move(0, -8, -140) @ spin(UP, 90), color="yellow")
    model.add("3298", pose=move(0, -24, 70) @ spin(UP, 180), color="yellow")
    for side in (1, -1):
        wheel(model, front.stud.near((50 * side, 0, -130)), side, back=False)
        wheel(model, rear.stud.near((50 * side, 0, 110)), side, back=True)
    return model


if __name__ == "__main__":
    from brickagent import view, parts
    m = build()
    for p in parts(m):
        print(p.stem, p.pos)
    check(m)
