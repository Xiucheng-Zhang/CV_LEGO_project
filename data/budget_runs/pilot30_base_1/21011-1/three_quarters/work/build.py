"""272-piece Brandenburg Gate with a simplified cornice and attic.

Preserve the original base, colonnades, side buildings, and sculpture poses.
Replace the three-course cornice with a single tied plate course, and omit
the small stepped ornaments around the attic. All parts come from the set.
"""
from pathlib import Path
from brickagent import Assembly, Pose


def build():
    model = Assembly('Brandenburg Gate')
    for line in (Path(__file__).parent / 'original/model.mpd').read_text().splitlines():
        a = line.split()
        if not a or a[0] != '1':
            continue
        stem = a[14][:-4]
        color = int(a[1])
        x, y, z = map(float, a[2:5])
        rot = tuple(map(float, a[5:14]))
        # Replace the original three-course cornice below.
        if y in (-136, -144, -152):
            continue
        # The upper attic has a clean rectangular profile.
        if y in (-160, -168, -176) and stem != '2456':
            continue
        # Green cap now follows the attic's narrower footprint.
        if y == -184 and color == 378 and abs(x) < 50:
            continue
        if y <= -152:
            y += 16
        # Seat the concealed base cross-ties on the same stud lattice.
        if stem == '2445' and z == -10:
            z = 0
        model.add(stem, color=color, pose=Pose(rot, (x,y,z)))
    # Three plates tie the attic to both halves of the colonnade.
    model.add('3795', color='black', pose=Pose(t=(0,-136,40)))
    for x in (-90,90):
        model.add('3021', color='tan', pose=Pose(t=(x,-136,40)))
    for z in (10,70):
        model.add('3460', color='tan', pose=Pose(t=(0,-136,z)))
        for x in (-100,100):
            model.add('3069b', color='tan', pose=Pose(t=(x,-136,z)))
    for x in (-30, 30):
        model.add('3069b', color='sand green',
                  pose=Pose((0,0,-1,0,1,0,1,0,0), (x,-168,60)))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
