from brickagent import Assembly, ID, UP, move, spin


def build():
    """Build a connected 26-piece tanker using only the original inventory."""
    model = Assembly('Shell tanker compact')
    turn = spin(UP, 90)
    # One continuous chassis carries both wheel assemblies.
    model.add('3832', color='black', pose=move(0, 0, 50) @ turn)
    for z in (-30, 130):
        model.add('122c01', color='black', pose=move(0, 8, z) @ spin(UP, 180))
        for x in (-30, 30):
            model.add('4084', color='black', pose=move(x, 14, z) @ spin(UP, -90 if x < 0 else 90))
    # The long yellow plate supports both the cab and the tank saddle.
    model.add('3795', color='yellow', pose=move(0, -8, 50) @ turn)
    base = model.add('4211', color='red', pose=move(0, -24, -30))
    sill = model.attach('3710', color='red', to=base.stud[4], by=('hole', 0), orient=ID)
    model.attach('3010', color='white', to=sill.stud[0], by=('hole', 0), orient=ID)
    right = model.attach('3821p60', color='white', to=base.stud[0], by=('hole', 0), orient=ID)
    model.attach('3822p60', color='white', to=base.stud[2], by=('hole', 0), orient=ID)
    wind = model.attach('3823', color='trans clear', to=right.stud[0], by=('hole', 1), orient=ID)
    model.attach('4213', color='white', to=wind.open[0], by=('hole', 0), orient=ID)
    # Inverted slopes spread the narrow frame into the tank's four-stud width.
    for x, angle in ((-10, -90), (10, 90)):
        model.add('3660b', color='yellow', pose=move(x, -32, 90) @ spin(UP, angle))
    for x in (-30, 30):
        model.add('3460', color='red', pose=move(x, -40, 90) @ turn)
        model.add('3009', color='white', pose=move(x, -64, 110) @ turn)
    for part, z in (('3038', 60), ('3037', 130)):
        for x, angle in ((-10, -90), (10, 90)):
            model.add(part, color='white', pose=move(x, -88, z) @ spin(UP, angle))
    # Close the tank's rear between its two longitudinal side walls.
    model.add('3004', color='white', pose=move(0, -64, 160))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
