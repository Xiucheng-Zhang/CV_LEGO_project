"""A fourteen-piece, compact Thanos with his printed Infinity Gauntlet."""
from brickagent import Assembly, ID, UP, spin


def build():
    m = Assembly('Thanos')
    base = m.add('3958', color='black')
    belt = m.attach('3022', to=base.stud.near((-10, 0, -10)),
                    by=('hole', 0), orient=ID, color='pearl gold')
    chest = m.attach('3010py0', to=belt.stud[0], by=('hole', 1),
                     orient=ID, color='dark blue')
    back = m.attach('3010', to=belt.stud[1], by=('hole', 1),
                    orient=ID, color='dark blue')
    front_core = m.attach('22885', to=chest.stud[1], by=('hole', 0),
                          orient=ID, color='light bluish grey')
    back_core = m.attach('22885', to=back.stud[1], by=('hole', 2),
                         orient=spin(UP, 180), color='light bluish grey')
    front = spin((1, 0, 0), 90)
    rear = spin((1, 0, 0), -90)
    face = m.attach('92593', to=front_core.open[0], by=('hole', 1),
                    orient=front, color='medium lavender')
    m.attach('87079', to=back_core.open.near((-10, -62, 20)),
             by=('hole', 2), orient=rear, color='medium lavender')
    m.attach('3020', to=front_core.stud[0], by=('hole', 2),
             orient=ID, color='medium lavender')
    for index in (0, 1):
        m.attach('98138pz0', to=face.stud[index], by=('tube', 0),
                 orient=front, color='black')
    m.attach('2431pzi', to=front_core.open[2], by=('hole', 1),
             orient=front, color='medium lavender')
    arm_turn = spin(UP, 90)
    arm = m.attach('99780', to=back.stud[3],
                   by=('hole', 1), orient=arm_turn, color='black')
    m.attach('3069bpzj', to=arm.open[0], by=('hole', 0),
             orient=arm_turn @ front, color='pearl gold')
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
