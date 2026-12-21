from pathlib import Path

from brickagent import Assembly, Pose

# Original part indices that are omitted: exact duplicate poses (15, 84),
# loose/unsupported subassemblies (landing gear, control sticks, propeller
# blades+pins), decorative wing-tip leaves, and four hidden cabin panels.
_OMIT = (
    {15, 84, 146, 147, 154, 163, 165, 174}
    | set(range(176, 190))
    | {53, 127, 128, 155, 156, 157, 158, 159, 160, 161, 162, 164,
       166, 167, 168, 169, 170, 171, 172, 173, 175}
    | {129, 130, 131, 132}
)


def build():
    model = Assembly("Island Hopper")
    src = Path(__file__).resolve().parent / "original" / "model.mpd"
    index = -1
    for line in src.read_text().splitlines():
        fields = line.split()
        if not fields or fields[0] != "1":
            continue
        index += 1
        if index in _OMIT:
            continue
        color = int(fields[1])
        x, y, z = map(float, fields[2:5])
        rot = tuple(map(float, fields[5:14]))
        stem = fields[14].split(".")[0]
        model.add(stem, pose=Pose(rot, (x, y, z)), color=color)
    return model


if __name__ == "__main__":
    from brickagent import check, connections, parts

    m = build()
    check(m)
    print("parts:", len(parts(m)), "components:", len(connections(m).components))
