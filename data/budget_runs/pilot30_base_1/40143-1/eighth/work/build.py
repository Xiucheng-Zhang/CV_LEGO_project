"""A 26-piece Bricktober bakery: two blue storeys and a croissant sign."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly("Little Bricktober Bakery")
    base = model.add("3035", color="black")

    def on(stem, support, xyz, color, orient=ID, hole=0):
        return model.attach(stem, to=support.stud.near(xyz),
                            by=("hole", hole), orient=orient, color=color)

    # The 8 by 4 foundation leaves a narrow pavement in front of the shop.
    on("3460", base, (-70, 0, -30), "green")
    left = on("98283", base, (-70, 0, 10), "sand green")
    right = on("98283", base, (50, 0, 10), "sand green")
    on("98283", base, (-10, 0, 10), "sand green")

    first = on("3034", left, (-70, -24, 10), "white")
    sign = on("11211", first, (-10, 0, 10), "tan")
    plaque = model.attach("15573", to=sign.open[0], by=("hole", 0),
                          orient=spin((1, 0, 0), 90), color="dark bluish grey")
    model.attach("33125", to=plaque.open[0], by=("hole", 0),
                 orient=spin((1, 0, 0), 90) @ spin(UP, 90), color="dark orange")
    for level in range(2):
        pillars = []
        for x in (-70, 50):
            for z in (10, 30):
                pillars.append(on("4216", first, (x, 0, z), "sand blue"))
        if level == 0:
            first = on("3034", pillars[0], (-70, 0, 10), "white")
        else:
            # White cornices frame the paired roof sections.
            front = on("4510", pillars[0], (-70, 0, 10), "white")
            rear = on("3666", pillars[1], (-50, 0, 30), "white")
            for row in (10, 30):
                for x in ((-60, -20, 20, 60) if row == 10 else (-20, 20)):
                    support = front if row == 10 else rear
                    rotation = ID if row == 10 else spin(UP, 180)
                    target_x = x - 10 if rotation is ID else x + 10
                    on("85984", support, (target_x, 0, row), "black", rotation)
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
