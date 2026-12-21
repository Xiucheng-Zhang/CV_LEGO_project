"""A reduced-parts Bricktober theater, retaining its original outer dimensions."""
from pathlib import Path
from brickagent import Assembly, Pose

# Omit hidden infill, tiny window infill, duplicate paving, and minor fixtures.
OMITTED = {
    5, *range(12, 20), 30, 31, 36, 37, 40, 41, 46, 47,
    *range(59, 67), 67, 68, 73, 82, 83, 104, 133, 134,
}


def build():
    model = Assembly("Bricktober theater - reduced")
    lines = (Path(__file__).parent / 'original' / 'model.mpd').read_text().splitlines()
    records = [line.split() for line in lines if line.startswith('1 ')]
    placed = {}
    deferred = {120, 121, 122, 123, 127, 128, 129, 130, 131}
    order = [i for i in range(len(records)) if i not in deferred]
    order += [122, 123, 120, 121, 131, 127, 128, 129, 130]
    for index in order:
        fields = records[index]
        if index in OMITTED:
            continue
        position = tuple(map(float, fields[2:5]))
        rotation = tuple(map(float, fields[5:14]))
        if index in (0, 4):
            # The long rear plate makes full-width paving; the shorter hidden
            # plate supports the rear wall between the two side foundations.
            position = (-10, -8, -60 if index == 0 else 60)
            rotation = (1, 0, 0, 0, 1, 0, 0, 0, 1)
        stem = fields[14].removesuffix('.dat')
        orient = Pose(rotation)
        if index in (122, 123):
            item = model.attach(stem, color=int(fields[1]),
                to=placed[84 if index == 122 else 85].open[0],
                by=('post', 0), orient=orient)
        elif index in (120, 121):
            item = model.attach(stem, color=int(fields[1]),
                to=placed[index + 2].tube[0], by=('stud', 0), orient=orient)
        elif index == 131:
            item = model.attach(stem, color=int(fields[1]),
                to=placed[107].open[0], by=('post', 2), orient=orient)
        elif index in (127, 128, 129, 130):
            item = model.attach(stem, color=int(fields[1]),
                to=placed[131].stud[index - 127], by=('tube', 0), orient=orient)
        else:
            item = model.add(stem, color=int(fields[1]), pose=Pose(rotation, position))
        placed[index] = item
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
