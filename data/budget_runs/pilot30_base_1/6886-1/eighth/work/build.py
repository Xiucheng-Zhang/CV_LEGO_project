from brickagent import Assembly, ID, UP, spin


def build():
    """Build a connected, 15-piece interpretation using the original stock."""
    m = Assembly('Galactic Peace Keeper - reduced')
    turn = spin(UP, 90)
    back = spin(UP, 180)

    # A long central plate ties the nose and rear hull together.
    base = m.add('3034', color='blue', pose=turn)
    rear = m.attach('4857', to=base.stud.near((-10, 0, 30)), by=('hole', 9), orient=ID, color='blue')
    nose = m.attach('4856', to=base.stud.near((10, 0, -50)), by=('hole', 0), orient=back, color='black')

    # Keep the original canopy and its matching hinge at cockpit height.
    lower = m.attach('3004', to=rear.stud[2], by=('hole', 0), orient=ID, color='blue')
    upper = m.attach('3004', to=lower.stud[0], by=('hole', 0), orient=ID, color='blue')
    hinge = m.attach('4315', to=upper.stud[0], by=('hole', 1), orient=ID, color='blue')
    m.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')

    # Each headlight brick supports a large fairing and a rear police panel.
    bar = m.attach('3460', to=rear.hole[2], by=('stud', 3), orient=ID, color='black')
    for x, panel, orient in [(-50, '2468p53', spin((1, 0, 0), 90) @ back), (50, '2468p54', spin((1, 0, 0), 90) @ spin(UP, 90))]:
        mount = m.attach('4070', to=bar.stud.near((x, -16, 50)), by=('hole', 1), orient=ID, color='blue')
        m.attach(panel, to=mount.open[0], by=('hole', 0), orient=orient, color='black')
        cargo = '2362ap53' if x < 0 else '2362ap54'
        cargo_turn = spin((1, 0, 0), 90) @ spin(UP, 90 if x < 0 else -90)
        m.attach(cargo, to=mount.hole[0], by=('stud', 0 if x < 0 else 1), orient=cargo_turn, color='black')

    # One broad blue element fills the rear cargo section.
    m.attach('4854', to=rear.stud.near((10, -24, 70)), by=('hole', 0), orient=turn, color='blue')
    return m


if __name__ == '__main__':
    from brickagent import check
    check(build())
