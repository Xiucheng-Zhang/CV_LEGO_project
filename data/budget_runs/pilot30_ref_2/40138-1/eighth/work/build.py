"""A compact Christmas train, using 27 pieces from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Christmas train')
    along = spin(UP, 90)
    # Three red decks, tied together by one white plate above the joins.
    engine = m.add('3031', pose=move(0, 0, 20), color='red')
    tender = m.add('3020', pose=move(0, 0, 100) @ along, color='red')
    coach = m.add('3031', pose=move(0, 0, 180), color='red')
    spine = m.add('3795', pose=move(0, -8, 100) @ along, color='white')

    for deck, z, shade in ((engine, 20, 'dark green'), (tender, 100, 'dark green'), (coach, 200, 'red')):
        spacer = m.attach('3023b', to=deck.hole.near((-10, 8, z-10)),
                          by=('stud', 0), orient=ID, color=shade)
        axle = m.attach('4600', to=spacer.hole.near((-10, 16, z-10)),
                        by=('stud', 0), orient=ID, color='black')
        for i in range(2):
            m.attach('93595', to=axle.hinge[i], by=('hinge', 0), color='black')

    # Glazed cab, with a broad green curved canopy.
    for x in (-30, 30):
        m.add('60592c01', pose=move(x, -48, 40) @ along, color='red')
    m.add('88930', pose=move(0, -48, 40), color='dark green')

    # Horizontal red boiler and the upright chimney on its nose.
    holder = m.attach('99207', to=spine.stud.near((-10, -8, 50)),
                      by=('hole', 0), orient=ID, color='black')
    forward = spin((1, 0, 0), 90)
    barrel = m.attach('6143', to=holder.open[0], by=('hole', 1),
                      orient=forward, color='red')
    chimney_pose = spin((0, 0, 1), 180) @ spin((1, 0, 0), 90)
    lip = m.attach('99780', to=barrel.stud[1], by=('hole', 1),
                   orient=chimney_pose, color='red')
    m.attach('3062b', to=lip.open[0], by=('tube', 0), orient=ID, color='red')

    # A curved green side describes the low open goods wagon.
    m.add('6191', pose=move(10, -40, 100) @ along, color='dark green')

    # Rear passenger carriage with a matching curved canopy.
    for x in (-30, 30):
        m.add('60592c01', pose=move(x, -48, 180) @ along, color='red')
    m.add('88930', pose=move(0, -48, 180), color='dark green')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
