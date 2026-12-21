from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Pizza place')
    base = model.add('3036', color='black')

    # Two masonry side walls support a shallow storefront and its upper floor.
    left = model.attach('98283', to=base.stud.near((-30, 0, 10)),
                        by=('hole', 0), orient=spin(UP, 90), color='medium nougat')
    right = model.attach('98283', to=base.stud.near((30, 0, 10)),
                         by=('hole', 0), orient=spin(UP, 90), color='medium nougat')
    floor = model.attach('3795', to=left.stud.near((-30, -24, 10)),
                         by=('hole', 3), orient=ID, color='light bluish grey')

    upper = model.attach('15533', to=floor.stud.near((-30, -32, 10)),
                         by=('hole', 0), orient=ID, color='medium nougat')
    for x, color in zip((-30, -10, 10, 30), ('green', 'white', 'red', 'green')):
        model.attach('11477', to=floor.stud.near((x, -32, -10)),
                     by=('hole', 0), orient=ID, color=color)

    sign = model.attach('11211', to=upper.stud[1], by=('hole', 0),
                        orient=ID, color='red')
    model.attach('4150p02', to=sign.open[0], by=('hole', 1),
                 orient=spin((1, 0, 0), 90), color='yellow')
    model.attach('3795', to=sign.stud[0], by=('hole', 4),
                 orient=ID, color='light bluish grey')

    pole = model.attach('64644', to=base.stud.near((-50, 0, -30)),
                        by=('tube', 0), orient=ID, color='black')
    model.attach('4740', to=pole.open[0], by=('tube', 0), orient=ID, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
