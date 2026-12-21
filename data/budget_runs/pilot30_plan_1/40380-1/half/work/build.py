"""A hollow Easter sheep with two painted eggs and a tulip (96 pieces)."""
from brickagent import Assembly, ID, UP, Pose, spin


def build():
    model = Assembly('Easter sheep')

    def put(part, color, xyz, rot=None):
        return model.add(part, color=color, pose=Pose(t=xyz, rot=rot or ID.rot))

    front = (1, 0, 0, 0, 0, -1, 0, 1, 0)
    back = (1, 0, 0, 0, 0, 1, 0, -1, 0)
    left = (0, 1, 0, -1, 0, 0, 0, 0, 1)
    right = (0, -1, 0, -1, 0, 0, 0, 0, -1)
    quarter = (0, 0, 1, 0, 1, 0, -1, 0, 0)

    # All three ground platforms are joined by the long underside tie.
    put('3958', 'black', (0, 32, 0))
    put('4477', 'black', (0, 40, 50))
    put('41740', 'black', (0, 24, -10))
    put('30565', 'lime', (-100, 32, 20), quarter)
    put('30565', 'lime', (100, 32, 20))
    for x in (-120, 120):
        put('3023b', 'lime', (x, 40, 50))
    for x in (-60, 60):
        put('4032a', 'dark bluish grey', (x, 40, 0))
    for x in (-30, 30):
        put('3004', 'light bluish grey', (x, 0, 0), quarter)
    put('3031', 'white', (0, -8, 0))

    # Closed perimeter rings provide both the structure and skin mounts.
    ring = [(-20, -30, 0), (20, -30, 0), (30, 0, 90),
            (20, 30, 180), (-20, 30, 180), (-30, 0, -90)]
    for level, y in enumerate((-48, -96, -136)):
        colors = (['white'] * 6 if level == 0 else
                  ['tan'] * 6 if level == 1 else
                  ['red', 'tan', 'white', 'tan', 'tan', 'white'])
        layer_ring = ring if level < 2 else [(0, -30, 0), (30, -20, 90), (30, 20, 90), (0, 30, 180), (-30, -20, -90), (-30, 20, -90)]
        for (x, z, angle), c in zip(layer_ring, colors):
            put('22885', c, (x, y, z), spin(UP, angle).rot)
        if level == 0:
            put('3031', 'white', (0, -56, 0))

    # White belly, rump, and lower side panels.
    belly = put('3021', 'white', (0, -18, -48), (0, 0, 1, 1, 0, 0, 0, 1, 0))
    put('3021', 'white', (0, -18, 48), (0, 0, -1, 1, 0, 0, 0, -1, 0))
    put('3022', 'white', (-48, -28, 0), (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put('3022', 'white', (48, -28, 0), (0, -1, 0, 1, 0, 0, 0, 0, 1))
    put('11476', 'light bluish grey', (-56, -18, 0), (0, 1, 0, 0, 0, -1, -1, 0, 0))
    put('11476', 'light bluish grey', (56, -28, -10), (0, -1, 0, 1, 0, 0, 0, 0, 1))
    put('93552p03', 'reddish brown', (54, -9.25, -30))

    # Broad head: white cheeks and a studded white back.
    for x, side in ((-48, left), (48, right)):
        put('3710', 'white', (x, -96, 30), side)
        put('3623', 'white', (x, -86, 10), side)
        put('3020', 'white', (x, -96, -20),
            (0, 1, 0, 1, 0, 0, 0, 0, -1) if x < 0 else
            (0, -1, 0, 1, 0, 0, 0, 0, 1))
    rear = put('3031', 'white', (0, -96, 48), back)

    # Wide gray face with printed eyes and a projecting snout.
    for x in (-20, 20):
        put('3021', 'light bluish grey', (x, -86, -48), (0, 0, -1, -1, 0, 0, 0, 1, 0))
    put('87079', 'light bluish grey', (0, -116, -56), front)
    put('3710', 'light bluish grey', (0, -86, -56), front)
    put('85984', 'light bluish grey', (0, -86, -56), (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    # Offset-stud plate supplies the two nostril bumps directly.
    put('15573', 'light bluish grey', (0, -66, -56), front)
    put('34103', 'light bluish grey', (0, -66, -64), front)
    for x in (-30, 30):
        put('98138pz1', 'black', (x, -86, -64), front)

    # Crown and the small curled forelock.
    put('3020', 'white', (0, -144, -20))
    put('3710', 'white', (0, -144, 30))
    for x in (-20, 20):
        put('99780', 'white', (x, -126, -48), (-1, 0, 0, 0, 0, 1, 0, 1, 0))
    for x in (-10, 30):
        put('49307', 'white', (x, -140, -50), quarter)
    put('3024', 'white', (10, -148, -50))
    put('15429', 'white', (10, -148, -50), spin(UP, 180).rot)

    # Hinged, drooping ears.
    for sign in (-1, 1):
        put('60478', 'light bluish grey', (20 * sign, -144, 10),
                     ID.rot if sign == 1 else spin(UP, 180).rot)
        # Native clip poses reproduce the gentle outward ear angle.
        a, b = 0.8191496973652, 0.573579788090986
        clip_rot = ((0, -a, b, 0, b, a, -1, 0, 0) if sign == 1 else
                    (0, a, -b, 0, b, a, 1, 0, 0))
        ear_rot = ((0, -a, -b, 0, b, -a, 1, 0, 0) if sign == 1 else
                   (0, a, b, 0, b, -a, -1, 0, 0))
        put('61252', 'light bluish grey', (sign * 63.10988, -126.764, 10), clip_rot)
        put('11477', 'light bluish grey', (sign * 62.29248, -113.984, 10), ear_rot)

    # Sparse curls keep the fleece readable without the original dense mosaic.
    for target, indices in ((belly, (0, 3, 4)), (rear, (0, 5, 15))):
        for i in indices:
            model.attach('98138', to=target.stud[i], by=('tube', 0), color='white')
    put('3022', 'white', (0, -152, 0))
    put('49307', 'white', (10, -152, 10), quarter)

    # Two eggs, with their distinctive three-color bands.
    put('3623', 'light bluish grey', (110, 24, 50))
    put('3040b', 'dark bluish grey', (110, 0, 50), (0, 0, -1, 0, 1, 0, 1, 0, 0))
    for x, y, z, lower, band, upper in (
        (110, -32, 50, 'yellow', 'orange', 'medium azure'),
        (90, 0, 10, 'red', 'dark purple', 'dark turquoise')):
        put('24947', lower, (x, y, z))
        put('4032a', band, (x, y - 8, z))
        put('30367b', upper, (x, y - 32, z))

    # Tulip: stem, three leaves, and four layered coral-and-yellow petals.
    stem = put('3062b', 'green', (-110, 8, 50))
    leaf = model.attach('32607', to=stem.open[0], by=('tube', 0),
                        orient=spin(UP, 135), color='bright green')
    center = model.attach('4733', to=leaf.open[0], by=('hole', 0), orient=ID, color='lime')
    petal_rotations = [
        (0, 1, 0, 0, 0, 1, 1, 0, 0),
        (-1, 0, 0, 0, 0, 1, 0, 1, 0),
        (1, 0, 0, 0, 0, 1, 0, -1, 0),
        (0, -1, 0, 0, 0, 1, -1, 0, 0),
    ]
    for i, rotation in enumerate(petal_rotations, 1):
        petal = model.attach('11477', to=center.open[i], by=('hole', 1),
                             orient=Pose(rot=rotation) @ spin(UP, 180), color='coral')
        model.attach('49668', to=petal.hole[0], by=('stud', 0),
                     orient=Pose(rot=rotation), color='bright light orange')
    put('95343', 'reddish brown', (-90, 32, 30))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
