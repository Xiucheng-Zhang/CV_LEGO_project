from pathlib import Path

from brickagent import Assembly, Pose


def build():
    model = Assembly("Brandenburg Gate — reduced")
    for line in (Path(__file__).parent / "original" / "model.mpd").read_text().splitlines():
        fields = line.split()
        if not fields or fields[0] != "1":
            continue
        color = int(fields[1])
        x, y, z = map(float, fields[2:5])
        stem = fields[14].removesuffix(".dat")
        # The fences carry the pavilion roofs without solid brick cores.
        if stem == "3001":
            continue
        # Retain the structural paving, but expose its studs between buildings.
        if color == 71 and stem in {"3068b", "6636", "2431"}:
            continue
        # Replace the elaborate offset capitals with a direct, lower cornice.
        if y in {-144, -152} or (y == -136 and stem == "6141"):
            continue
        if stem == "2445" and z == -10:
            continue
        # Two miniature columns carry the green central cap. Omit the
        # outer pair and small decorative steps, keeping the cap's height.
        if z == 10 and y in {-168, -176} and (
            stem in {"3070b", "3024"} or (stem == "6141" and abs(x) == 30)
        ):
            continue
        if z == 70 and y == -176 and stem == "3070b":
            continue
        if y <= -160:
            y += 16
        model.add(stem, color=color,
                  pose=Pose(tuple(map(float, fields[5:14])), (x, y, z)))
    return model


if __name__ == "__main__":
    from brickagent import check

    model = build()
    check(model)
    model.write("model.mpd")
