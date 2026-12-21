from pathlib import Path

from brickagent import Assembly, Pose


BASE_DROP = {
    1, 2, 3, 4, 7, 8, 10, 11, 23, 24, 30, 31, 32, 33, 34, 35, 36, 45, 46,
    47, 48, 51, 52, 56, 57, 58, 59, 60, 61, 62, 76, 77, 79, 82, 86,
    90, 94, 97, 98, 99, 100, 101, 104, 105, 106, 107, 108,
    109, 110, 111, 112, 113, 116, 117, 128, 130, 135, 136, 137, 140,
    141, 142, 143, 144, 145, 146, 147, 148,
}

EXTRA_DROP = {12, 13, 49, 50, 78, 53, 124, 131, 132, 133, 81, 83, 89}


def build():
    model = Assembly("space rover")
    source = Path(__file__).resolve().parent / "original" / "model.mpd"

    records = []
    with source.open() as stream:
        for line in stream:
            if not line.startswith("1 "):
                continue
            fields = line.split()
            records.append(
                (
                    fields[14].split(".")[0],
                    int(fields[1]),
                    tuple(map(float, fields[5:14])),
                    tuple(map(float, fields[2:5])),
                )
            )

    drop = BASE_DROP | EXTRA_DROP
    for index, (stem, color, rotation, position) in enumerate(records):
        if index in drop:
            continue
        x, y, z = position
        if index >= 96:
            y -= 12
        model.add(stem, color=color, pose=Pose(rotation, (x, y, z)))

    return model


if __name__ == "__main__":
    from brickagent import check, clashes, connections, parts, view

    model = build()
    print("pieces", len(parts(model)))
    print("components", len(connections(model).components))
    print("clashes", clashes(model))
    check(model)
    view(model, "preview.png")
