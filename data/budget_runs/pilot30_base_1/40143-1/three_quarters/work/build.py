"""A reduced-piece Bricktober Bakery with open windows and a seated roof."""
from pathlib import Path
from brickagent import Assembly, Pose


def build():
    model = Assembly("Bricktober Bakery - reduced")
    source = Path(__file__).parent / "original" / "model.mpd"
    for line in source.read_text().splitlines():
        fields = line.split()
        if not fields or fields[0] != "1":
            continue
        color = int(fields[1])
        x, y, z = map(float, fields[2:5])
        rot = tuple(map(float, fields[5:14]))
        stem = fields[14].removesuffix(".dat")
        # The blue wall pillars carry the floors; open recesses replace the
        # two-piece glazing stacks in each upper-floor window.
        if stem == "3024" and color == 47 and y in (-56, -64, -88, -96):
            continue
        # Omit hidden display fillers and their plinths. The storefront
        # awnings remain joined to the continuous band above them.
        if stem in ("3005", "3065") and color == 47:
            continue
        if stem == "15573" and y == 0 and z == 10:
            continue
        if stem == "15470" and y == 0 and z == 40:
            continue
        # The two rear ground-floor recesses also work as open windows.
        if stem == "3024" and color == 47 and z == 80 and y in (-16, -24):
            continue
        # Seat the roof panels directly on the top floor, eliminating twelve
        # individual round spacers while keeping the original roof outline.
        if stem == "6141" and color == 71 and y == -120:
            continue
        if y == -128 or (stem == "54200" and y == -120):
            y += 8
        model.add(stem, color=color, pose=Pose(rot=rot, t=(x, y, z)))
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
