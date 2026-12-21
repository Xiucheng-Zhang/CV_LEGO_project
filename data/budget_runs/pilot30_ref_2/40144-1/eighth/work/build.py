"""A compact seventeen-piece Toys R Us storefront."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_store')
    front = model.add('3030', pose=move(0, 0, -40), color='black')
    rear = model.add('3030', pose=move(0, 0, 40), color='black')
    # The long side walls bridge the seam in the two foundation plates.
    for x in (-50, 50):
        model.add('3010', pose=move(x, -24, 20) @ spin(UP, 90), color='white')
    back = model.add('3010', pose=move(0, -24, 50), color='white')
    # A blue lintel ties the side walls together and carries the raised roof.
    model.add('3666', pose=move(0, -32, -10), color='blue')
    facade = model.add('30414', pose=move(0, -56, -10), color='blue')
    model.add('3001', pose=move(0, -56, 20), color='blue')
    model.add('30414', pose=move(0, -56, 50) @ spin(UP, 180), color='blue')
    for z in (0, 40):
        model.add('87079', pose=move(0, -64, z), color='blue')
    model.attach('3069b', to=facade.open[1], by=('hole', 0),
                 orient=spin((1, 0, 0), 90), color='red')
    # Yellow entrance tucked beneath the red facade sign.
    pillars = []
    for x in (-30, 30):
        pillars.append(model.attach('3005', to=front.stud.near((x, 0, -30)),
                                    by=('hole', 0), orient=ID, color='yellow'))
    model.attach('2431', to=pillars[0].stud[0], by=('hole', 0), orient=ID, color='yellow')
    for x in (-70, 70):
        model.attach('59900', to=front.stud.near((x, 0, -50)),
                     by=('tube', 0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
