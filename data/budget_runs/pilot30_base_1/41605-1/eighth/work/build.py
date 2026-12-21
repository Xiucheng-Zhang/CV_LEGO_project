from brickagent import Assembly, ID, UP, spin


def build():
    """Build a connected 14-piece Thanos using only the original inventory."""
    model = Assembly('Thanos compact')
    # The bracket between torso bricks also carries the Infinity Gauntlet.
    base = model.add('3958', color='black')
    body = model.attach('3010', to=base.stud.near((-30, 0, -10)), by=('hole', 0), orient=ID, color='dark blue')
    cuff = model.attach('99780', to=body.stud[3], by=('hole', 0), orient=spin(UP, 90), color='black')
    chest = model.attach('3010py0', to=cuff.stud[0], by=('hole', 3), orient=ID, color='dark blue')

    # A small SNOT core carries the lavender face, back, and studded crown.
    floor = model.attach('3020', to=chest.stud[0], by=('hole', 0), orient=ID, color='medium lavender')
    front = model.attach('22885', to=floor.stud[2], by=('hole', 0), orient=ID, color='light bluish grey')
    back = model.attach('22885', to=floor.stud[5], by=('hole', 0), orient=spin(UP, 180), color='light bluish grey')

    # Keep the original printed eyes and chin for recognition at this scale.
    facing = spin((1, 0, 0), 90)
    face = model.attach('3020', to=front.open[0], by=('hole', 3), orient=facing, color='medium lavender')
    for i in (1, 7):
        model.attach('98138pz0', to=face.stud[i], by=('tube', 0), orient=facing, color='black')
    model.attach('2431pzi', to=face.stud[0], by=('hole', 0), orient=facing, color='medium lavender')
    model.attach('3020', to=front.stud[0], by=('hole', 2), orient=ID, color='medium lavender')
    model.attach('87079', to=back.open[0], by=('hole', 4), orient=spin((1, 0, 0), -90), color='medium lavender')
    model.attach('3069bpzj', to=cuff.open[0], by=('hole', 1), orient=spin((0, 0, 1), 90), color='pearl gold')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
