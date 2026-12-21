from pathlib import Path

from brickagent import Assembly, Pose, check, parts


COLORS = {
    0: "black",
    1: "blue",
    4: "red",
    7: "light grey",
    15: "white",
    36: "trans red",
    46: "trans yellow",
    47: "trans clear",
}

# Pieces omitted from the original 133-piece model. This keeps the truck's
# silhouette, ten wheels, cab doors, front lights, and white hood at 100 pieces.
OMITTED = {
    1, 9, 17, 18, 20, 21, 46, 48, 49, 53, 54, 55, 56, 57, 62, 63, 66, 67,
    68, 76, 77, 84, 85, 91, 95, 96, 104, 105, 116, 117, 120, 131, 132,
}


def build():
    model = Assembly("mail_truck")
    model_path = Path(__file__).resolve().parent / "original" / "model.mpd"

    index = 0
    for line in model_path.read_text().splitlines():
        fields = line.split()
        if not fields or fields[0] != "1":
            continue

        if index not in OMITTED:
            color = COLORS[int(fields[1])]
            x, y, z = map(float, fields[2:5])
            rotation = tuple(map(float, fields[5:14]))
            stem = fields[14].split(".")[0]
            model.add(stem, color=color, pose=Pose(rot=rotation, t=(x, y, z)))
        index += 1

    return model


if __name__ == "__main__":
    model = build()
    print(f"pieces: {len(parts(model))}")
    check(model)
    model.write("model.mpd")
