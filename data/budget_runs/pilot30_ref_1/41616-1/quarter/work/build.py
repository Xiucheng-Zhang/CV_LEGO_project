"""A compact Hermione, preserving her printed face, uniform, and curved hair."""
from brickagent import Assembly, ID, move, spin


def build():
    m = Assembly('Hermione - 32 pieces')
    front = spin((1, 0, 0), 90)
    # One broad foot and a plate unite the hollow, lightweight torso.
    base = m.add('3958', color='black')
    foot = m.attach('3001', to=base.stud.near((-30, 0, -10)), by=('hole', 0), orient=ID, color='dark bluish grey')
    deck = m.attach('3031', to=foot.stud[0], by=('hole', 1), orient=ID, color='light bluish grey')
    m.add('3004pz3', pose=move(0, -56, -30), color='light bluish grey')
    m.add('3010', pose=move(0, -56, 30), color='light bluish grey')
    arms = []
    for side in (-1, 1):
        rot = spin((0, 1, 0), -side * 90)
        arms.append(m.add('11211', pose=move(side * 30, -56, 0) @ rot, color='light bluish grey'))
    # Four side-stud bricks form a ring, leaving the head's centre empty.
    head_front = m.add('22885', pose=move(0, -96, -30), color='light bluish grey')
    head_back = m.add('22885', pose=move(0, -96, 30) @ spin((0, 1, 0), 180), color='light bluish grey')
    head_sides = []
    for side in (-1, 1):
        head_sides.append(m.add('22885', pose=move(side * 30, -96, 0) @ spin((0, 1, 0), -side * 90), color='light bluish grey'))
    # The face is a single tan backing with a brow for the two printed eyes.
    face = m.attach('3020', to=head_front.open[0], by=('hole', 3), orient=front, color='tan')
    eye_row = m.attach('92593', to=face.stud[0], by=('hole', 0), orient=front, color='tan')
    brow = m.attach('3710', to=face.stud[1], by=('hole', 0), orient=front, color='tan')
    for c in eye_row.stud:
        m.attach('98138pz1', to=c, by=('tube', 0), orient=front, color='black')
    # Broad curved panels cover the sides and back of the head.
    for holder, turn in [(head_sides[0], 90), (head_sides[1], -90)]:
        orient = spin((0, 1, 0), turn) @ front @ spin((0, 1, 0), 180)
        for i in (0, 1):
            m.attach('15068', to=holder.open[i], by=('hole', 2 if i == 0 else 3), orient=orient, color='reddish brown')
    rear = m.attach('3020', to=head_back.open[0], by=('hole', 3), orient=spin((0, 1, 0), 180) @ front, color='reddish brown')
    # The central cap supports four curves, whose outer edges seat on the ring.
    m.add('3020', pose=move(0, -104, 0) @ spin((0, 1, 0), 90), color='reddish brown')
    for x in (-20, 20):
        for z in (-20, 20):
            m.add('15068', pose=move(x, -96, z) @ spin((0, 1, 0), 90 if x < 0 else -90), color='reddish brown')
    # Two locks frame the forehead.
    for i, turn in ((0, 90), (3, -90)):
        m.attach('11477', to=brow.stud[i], by=('hole', 1), orient=front @ spin((0, 1, 0), turn), color='reddish brown')
    sleeve = m.attach('3023b', to=arms[0].open[0], by=('hole', 0), orient=spin((0, 1, 0), 90) @ front, color='light bluish grey')
    hand = m.attach('11476', to=sleeve.stud[0], by=('hole', 0), orient=spin((0, 1, 0), 90) @ front, color='tan')
    m.attach('30374', to=hand.clip[0], by=('bar', 0), color='dark brown')
    m.attach('3023b', to=arms[1].open[0], by=('hole', 0), orient=spin((0, 1, 0), -90) @ front, color='tan')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
