"""An Easter sheep, made from 48 of the original set's pieces."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    model = Assembly('Easter sheep')
    front = Pose((1, 0, 0, 0, 0, -1, 0, 1, 0))
    back = Pose((1, 0, 0, 0, 0, 1, 0, -1, 0))
    right = Pose((0, -1, 0, 1, 0, 0, 0, 0, 1))
    left = Pose((0, 1, 0, -1, 0, 0, 0, 0, 1))

    def add(part, color, xyz, orientation=ID):
        return model.add(part, color=color, pose=move(*xyz) @ orientation)

    # The long plate beneath the plinth ties both curved grass patches to it.
    add('3958', 'black', (0, 0, 0))
    add('4477', 'black', (0, 8, 30))
    add('3666', 'black', (0, 8, -50))
    grass_r = add('30565', 'lime', (100, 0, 20))
    grass_l = add('30565', 'lime', (-100, 0, 20), spin(UP, -90))

    for x in (-30, 30):
        add('3004', 'light bluish grey', (x, -24, 0), spin(UP, 90))
    for z in (-20, 20):
        add('3020', 'white', (0, -32, z))

    # White lower supports form the torso; concealed tan bricks carry the head.
    for y in (-72, -112, -152):
        if y in (-72, -112):
            add('22885', 'white', (0, y, -30))
            add('22885', 'white', (0, y, 30), spin(UP, 180))
        side_color = 'tan' if y == -112 else 'white'
        add('22885', side_color, (-30, y, 0), spin(UP, -90))
        add('22885', side_color, (30, y, 0), spin(UP, 90))
    side_l = add('3031', 'white', (-48, -112, 0), left)
    side_r = add('3031', 'white', (48, -112, 0), right)
    add('3031', 'white', (0, -112, 48), back)
    for z in (-20, 20):
        add('3020', 'white', (0, -160, z))

    # Gray face, characteristic printed eyes, sloping nose and two nostrils.
    face_rot = Pose((0, 0, -1, -1, 0, 0, 0, 1, 0))
    for x in (-20, 20):
        add('3021', 'light bluish grey', (x, -102, -48), face_rot)
    add('87079', 'light bluish grey', (0, -132, -56), front)
    for x in (-30, 30):
        add('98138pz1', 'black', (x, -102, -56), front)
    add('15573', 'light bluish grey', (0, -82, -56), front)
    add('85984', 'light bluish grey', (0, -102, -48), Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0)))
    add('34103', 'light bluish grey', (0, -82, -64), front)

    # Curved gray ears hang down directly from the white side panels.
    for panel, x in ((side_l, -48), (side_r, 48)):
        # Local slope length points down the sheep's side.
        ear_rot = Pose((0, -1 if x > 0 else 1, 0, 0, 0, 1, -1 if x > 0 else 1, 0, 0))
        model.attach('11477', color='light bluish grey',
                     to=panel.stud.near((x, -142, 10)), by=('hole', 1), orient=ear_rot)

    # Two complete, banded Easter eggs.
    for xyz, bottom_color, band_color, top_color in (
        ((90, 0, 10), 'red', 'dark purple', 'dark turquoise'),
        ((110, 0, 50), 'yellow', 'orange', 'medium azure'),
    ):
        egg = model.attach('24947', color=bottom_color,
                           to=grass_r.stud.near(xyz), by=('tube', 0), orient=ID)
        band = model.attach('4032a', color=band_color, to=egg.open[0], by=('hole', 0), orient=ID)
        model.attach('30367b', color=top_color, to=band.stud[0], by=('hole', 0), orient=ID)

    # The pink tulip uses the original four curved petals.
    stem = model.attach('3062b', color='green', to=grass_l.stud.near((-110, 0, 50)), by=('tube', 0), orient=ID)
    flower = model.attach('4733', color='lime', to=stem.open[0], by=('hole', 0), orient=ID)
    petals = {}
    for index, orientation in ((1, Pose((0, 1, 0, 0, 0, -1, -1, 0, 0))),
                               (2, front), (3, Pose((-1, 0, 0, 0, 0, -1, 0, -1, 0))),
                               (4, Pose((0, -1, 0, 0, 0, -1, 1, 0, 0)))):
        petals[index] = model.attach('11477', color='coral', to=flower.open[index], by=('hole', 1), orient=orientation)
    # Two yellow pointed inner petals preserve the tulip's bright center.
    for index, orientation in ((2, Pose((-1, 0, 0, 0, 0, 1, 0, 1, 0))),
                               (3, Pose((1, 0, 0, 0, 0, 1, 0, -1, 0)))):
        model.attach('49668', color='bright light orange', to=petals[index].hole[0],
                     by=('stud', 0), orient=orientation)
    return model


if __name__ == '__main__':
    from brickagent import check
    sheep = build()
    check(sheep)
    sheep.write('model.mpd')
