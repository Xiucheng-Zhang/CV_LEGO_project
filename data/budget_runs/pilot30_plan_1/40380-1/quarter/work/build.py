from brickagent import Assembly, ID, UP, move, spin, Pose


def build():
    model = Assembly('Easter sheep, 48 pieces')
    grey = 'light bluish grey'
    front = spin((1, 0, 0), 90)
    rear = spin((1, 0, 0), -90)
    base = model.add('3958', color='black')
    # Garden wings overlap the pedestal by one row of studs.
    gardens = []
    for x, angle in [(-80, 90), (80, 0)]:
        gardens.append(model.add('30565', pose=move(x, -8, 20) @ spin(UP, angle), color='lime'))
    feet = []
    for x in (-30, 30):
        feet.append(model.attach('3004', to=base.stud.near((x, 0, -10)), by=('hole', 0),
                                 orient=spin(UP, 90), color=grey))
    floor = model.attach('3020', to=feet[0].stud.near((-30, -24, -10)),
                         by=('hole', 0), orient=ID, color='white')
    # Two rows of white walls, their studs facing front and rear.
    walls = {}
    for level in range(2):
        for z, angle in [(-10, 0), (10, 180)]:
            for x in (-20, 20):
                if level == 0:
                    target = floor.stud.near((x - 10, -32, z))
                else:
                    target = walls[0, x, z].stud.near((x - 10, -72, z))
                walls[level, x, z] = model.attach('22885', to=target,
                    by=('hole', 0 if angle == 0 else 2), orient=spin(UP, angle), color='white')
    crown = model.attach('3020', to=walls[1, -20, -10].stud[0], by=('hole', 0), orient=ID, color='white')
    chest = model.attach('3020', to=walls[0, -20, -10].open.near((-30, -62, -20)),
                         by=('hole', 1), orient=front, color='white')
    model.attach('3031', to=walls[0, -20, 10].open.near((-30, -42, 20)),
                 by=('hole', 3), orient=rear, color='white')
    faces = []
    for x in (-20, 20):
        faces.append(model.attach('3021', to=walls[1, x, -10].open.near((x-10, -102, -20)),
                     by=('hole', 3), orient=front @ spin(UP, 90), color=grey))
    for x in (-30, 30):
        face = faces[0 if x < 0 else 1]
        model.attach('98138pz1', to=face.stud.near((x, -102, -28)), by=('tube', 0), orient=front, color='black')
    model.attach('85984', to=faces[0].stud.near((-10, -102, -28)), by=('hole', 1),
                 orient=front @ spin(UP, 180), color=grey)
    model.attach('3710', to=faces[0].stud.near((-10, -82, -28)), by=('hole', 1), orient=front, color=grey)
    # Hinged ears hang clear of the smooth white side walls.
    ear_holders = []
    for side in (-1, 1):
        holder = model.attach('60478', to=crown.stud.near((side*10, -120, 10)),
            by=('hole', 0), orient=spin(UP, 0 if side == 1 else 180), color=grey)
        ear_holders.append(holder)
        # The native clip rotates about the handle's horizontal bar.
        orient = Pose(rot=(0, -side*0.8191520443, side*0.5735764364,
                           0, 0.5735764364, 0.8191520443,
                           -side, 0, 0))
        clip = model.attach('61252', to=holder.bar[0], by=('clip', 0), orient=orient, color=grey)
        model.attach('11477', to=clip.stud[0], by=('hole', 0),
                     orient=orient @ spin(UP, 180), color=grey)
    for x, holder in zip((-10, 10), ear_holders):
        model.attach('49307', to=holder.stud.near((x, -128, 10)), by=('hole', 0),
                     orient=spin(UP, 90 if x < 0 else -90), color='white')
    # Paintbrush clamped to the side of the chest panel.
    grip = model.attach('11476', to=chest.stud.near((30, -62, -28)), by=('hole', 1),
                         orient=front @ spin(UP, 90), color=grey)
    model.attach('93552p03', to=grip.clip[0], by=('bar', 0), orient=ID, color='reddish brown')
    # Complete eggs retain their original color bands and ovoid parts.
    for xyz, bottom_color, band_color, top_color in [
        ((70, -8, 10), 'red', 'dark purple', 'dark turquoise'),
        ((90, -8, 50), 'yellow', 'orange', 'medium azure')]:
        egg = model.attach('24947', to=gardens[1].stud.near(xyz), by=('tube', 0), color=bottom_color)
        band = model.attach('4032a', to=egg.open[0], by=('hole', 0), orient=ID, color=band_color)
        model.attach('30367b', to=band.stud[0], by=('hole', 0), orient=ID, color=top_color)
    stem = model.attach('3062b', to=gardens[0].stud.near((-90, -8, 50)), by=('tube', 0), color='green')
    leaves = model.attach('32607', to=stem.open[0], by=('tube', 0), color='bright green')
    flower = model.attach('4733', to=leaves.open[0], by=('hole', 0), orient=ID, color='lime')
    model.attach('6141', to=flower.open[0], by=('tube', 0), color='orange')
    for idx, angle in [(2, 0), (4, 90), (3, 180), (1, -90)]:
        model.attach('11477', to=flower.open[idx], by=('hole', 1),
                     orient=spin(UP, angle) @ front, color='coral')
    model.attach('95343', to=gardens[0].stud.near((-70, -8, 10)), by=('hole', 0), color='reddish brown')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
