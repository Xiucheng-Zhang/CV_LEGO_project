from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Miniature Art Deco cinema')
    pavement = model.add('3020', color='light bluish grey')
    foundation = model.attach('3020', to=pavement.stud.near((-30, 0, 10)),
                              by=('hole', 0), orient=ID,
                              color='light bluish grey')
    # The front faces negative Z. The offset plates form a small front step.
    lower_sides = []
    for x in (-30, 30):
        lower_sides.append(model.attach(
            '98283', to=foundation.stud.near((x, -8, 10)),
            by=('hole', 0), orient=spin(UP, 90), color='dark tan'))
    model.attach('3065', to=foundation.stud.near((-10, -8, 10)),
                 by=('hole', 0), orient=ID, color='trans clear')
    canopy = model.attach('3710', to=lower_sides[0].stud[0],
                          by=('hole', 0), orient=ID, color='white')
    upper_sides = []
    for lower in lower_sides:
        upper_sides.append(model.attach(
            '98283', to=lower.stud[1], by=('hole', 0),
            orient=spin(UP, 90), color='dark tan'))
    model.attach('87079', to=upper_sides[0].stud[0], by=('hole', 0),
                 orient=ID, color='dark blue')
    sign = model.attach('87087', to=canopy.stud[1], by=('hole', 0),
                        orient=ID, color='white')
    model.attach('6141', to=sign.open[0], by=('tube', 0), color='trans yellow')
    sign_top = model.attach('87087', to=sign.stud[0], by=('hole', 0),
                            orient=ID, color='white')
    model.attach('6141', to=sign_top.open[0], by=('tube', 0), color='trans yellow')
    model.attach('6091', to=sign_top.stud[0], by=('hole', 1),
                 orient=ID, color='white')
    model.attach('3069b', to=pavement.stud.near((-10, 0, -10)),
                 by=('hole', 0), orient=ID, color='red')
    for x in (-30, 30):
        model.attach('33291', to=pavement.stud.near((x, 0, -10)),
                     by=('tube', 0), orient=spin(UP, 45), color='bright green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
