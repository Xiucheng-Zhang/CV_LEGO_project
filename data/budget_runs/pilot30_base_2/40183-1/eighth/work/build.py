"""A compact nineteen-piece Bricktober town hall."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Town hall')
    quarter = spin(UP, 90)

    # Two narrow floor plates are tied together by the four-column portico.
    floors = []
    for x in (-20, 20):
        floor = model.add('3021', color='white', pose=move(x, 0, 0) @ quarter)
        floors.append(floor)
        lower = model.attach('3003', to=floor.stud.near((x-10, 0, 0)),
                             by=('hole', 0), orient=ID, color='tan')
        model.attach('3004', to=lower.stud.near((x + (-10 if x < 0 else 10), -24, 0)),
                     by=('hole', 0), orient=quarter, color='tan')
    columns = model.attach('15332', to=floors[0].stud.near((-30, 0, -20)),
                           by=('hole', 0), orient=ID, color='white')
    roofs = []
    for x, i in ((-20, 1), (20, 3)):
        roofs.append(model.attach('3021', to=columns.open[i], by=('hole', 0),
                                  orient=quarter, color='white'))
    # A two-stud square tower joins the two halves of the roof.
    plinth = model.attach('3022', to=roofs[0].stud.near((-10, -56, 0)),
                         by=('hole', 0), orient=ID, color='tan')
    plinth = model.attach('3022', to=plinth.stud[0], by=('hole', 0), orient=ID, color='tan')
    face = model.attach('11211', to=plinth.stud[0], by=('hole', 0), orient=ID, color='tan')
    model.attach('3004', to=plinth.stud[1], by=('hole', 0), orient=ID, color='tan')
    model.attach('30367b', to=face.stud[0], by=('hole', 0), orient=ID, color='light bluish grey')
    model.attach('4150p03', to=face.open[0], by=('hole', 3),
                 orient=spin((0, 0, 1), 90) @ spin((1, 0, 0), 90), color='white')
    for roof, x in zip(roofs, (-30, 30)):
        for z in (0, 20):
            model.attach('54200', to=roof.stud.near((x, -56, z)),
                         by=('hole', 0), orient=spin(UP, -90 if x < 0 else 90),
                         color='sand green')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
