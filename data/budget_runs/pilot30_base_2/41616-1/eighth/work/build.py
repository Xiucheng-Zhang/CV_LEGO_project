from brickagent import Assembly, ID, UP, move, spin


def build():
    """Build a 16-piece Hermione using only the original inventory."""
    m = Assembly('Hermione miniature')
    base = m.add('3031', color='light bluish grey')
    skirt = m.attach('3010pzl', to=base.stud.near((-30,0,-10)), by=('hole',0), orient=ID, color='dark bluish grey')
    shirt = m.attach('3004pz3', to=skirt.stud[1], by=('hole',0), orient=ID, color='light bluish grey')
    core = m.attach('22885', to=shirt.stud[0], by=('hole',0), orient=ID, color='light bluish grey')
    # Brown corner bricks wrap around the face support.
    m.add('2357', pose=move(-30,-88,10) @ spin(UP,270), color='reddish brown')
    m.add('2357', pose=move(30,-88,10) @ spin(UP,180), color='reddish brown')
    cap = m.attach('2420', to=core.stud[0], by=('hole',0), orient=ID, color='reddish brown')
    face = m.attach('3020', to=core.open.near((-10,-58,-20)), by=('hole',2), orient=spin((1,0,0),90), color='tan')
    for x in [-30,30]:
        m.attach('98138pz1', to=face.stud.near((x,-58,-28)), by=('tube',0), orient=spin((1,0,0),90), color='black')
    # The crown spans the central plate and the brown side bricks.
    for x, angle, z in [(-10,270,10),(10,90,-10)]:
        m.attach('15068', to=cap.stud.near((x,-96,z)), by=('hole',0), orient=spin(UP,angle), color='reddish brown')
    # Two curved slopes form the fringe above the eye row.
    for x in [-10,30]:
        m.attach('15068', to=face.stud.near((x,-78,-28)), by=('hole',0), orient=spin((1,0,0),90) @ spin(UP,180), color='reddish brown')
    hand = m.attach('11476', to=skirt.stud[0], by=('hole',0), orient=spin(UP,270), color='tan')
    m.attach('30374', to=hand.clip[0], by=('bar',0), slide=-20, color='dark brown')
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
