from pathlib import Path
from brickagent import Assembly, Pose, check, view

SELECT = [0,2,3,4,6,10,19,41,42,43,46,49,51,52,57,58,62,63,64,67,68,72,73,77,79]
REAR = [90, 91, 94, 92]
REAR_OFFSET = (30, 4, 12)

def _rows():
    out = []
    for line in Path("original/model.mpd").read_text().splitlines():
        t = line.split()
        if t and t[0] == "1":
            out.append((t[14].split("\\")[-1][:-4], int(t[1]),
                        Pose(tuple(map(float, t[5:14])), (float(t[2]), float(t[3]), float(t[4])))))
    return out

def build():
    rows = _rows()
    model = Assembly("model")
    for i in SELECT:
        stem, color, pose = rows[i]
        model.add(stem, pose=pose, color=color)
    dx, dy, dz = REAR_OFFSET
    for i in REAR:
        stem, color, pose = rows[i]
        model.add(
            stem,
            pose=Pose(pose.rot, (pose.t[0] + dx, pose.t[1] + dy, pose.t[2] + dz)),
            color=color,
        )
    return model

if __name__ == "__main__":
    m = build()
    check(m)
    view(m, "preview.png", az=30, el=25)
