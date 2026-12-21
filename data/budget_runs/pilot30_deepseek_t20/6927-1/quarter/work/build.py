from pathlib import Path

from brickagent import Assembly, ID, Pose, UP, spin

HERE = Path(__file__).resolve().parent

COLORS = {
    0: "black",
    1: "blue",
    7: "light grey",
    15: "white",
    33: "trans dark blue",
    34: "trans green",
    36: "trans red",
    46: "trans yellow",
    256: "rubber black",
}


def _source_parts():
    path = HERE / "original" / "model.mpd"
    return [line for line in path.open() if line.startswith("1 ")]


def _place(model, line, dy=0.0, dz=0.0):
    fields = line.split()
    code = int(fields[1])
    x, y, z = map(float, fields[2:5])
    rot = tuple(map(float, fields[5:14]))
    stem = fields[14].split(".")[0]
    return model.add(
        stem,
        pose=Pose(rot, (x, y + dy, z + dz)),
        color=COLORS.get(code, code),
    )


def build():
    lines = _source_parts()
    model = Assembly("all_terrain_vehicle")

    chassis = []
    for index in [0, 5, 6, 9, 14, 15, 16, 17, 18, 19, *range(64, 76)]:
        chassis.append(_place(model, lines[index]))
    deck = chassis[3]

    base = model.attach(
        "3036", to=deck.stud[6], by=("hole", 20), orient=ID, color="blue"
    )
    right = model.attach(
        "4033",
        to=base.stud.near((50, -40, 30)),
        by=("hole", 0),
        orient=spin(UP, 90),
        color="blue",
    )
    left = model.attach(
        "4033",
        to=base.stud.near((-50, -40, 30)),
        by=("hole", 0),
        orient=spin(UP, 90),
        color="blue",
    )
    model.attach(
        "4033",
        to=base.stud.near((-30, -40, 110)),
        by=("hole", 0),
        orient=ID,
        color="blue",
    )

    model.attach("3855b", to=right.hinge[0], by=("hinge", 0), color="trans yellow")
    model.attach("3855b", to=left.hinge[0], by=("hinge", 0), color="trans yellow")

    model.attach(
        "3036",
        to=right.open[0],
        by=("hole", 37),
        orient=ID,
        color="trans yellow",
    )

    canopy = model.attach(
        "4228",
        to=chassis[0].stud.near((-10, 0, -30)),
        by=("hole", 2),
        orient=ID,
        color="trans dark blue",
    )
    canopy2 = model.attach(
        "3939", to=canopy.open[0], by=("hole", 0), orient=ID, color="trans dark blue"
    )
    model.attach(
        "3939", to=canopy2.stud[0], by=("hole", 0), orient=ID, color="trans dark blue"
    )

    for index in range(154, 163):
        _place(model, lines[index], dy=68.0, dz=-100.0)

    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts, view

    model = build()
    check(model)
    model.write("model.mpd")
    view(model, "render_front.png", az=30, el=25)
    view(model, "render_back.png", az=210, el=25)
    print(f"{len(parts(model))} parts, {len(connections(model).components)} component")
