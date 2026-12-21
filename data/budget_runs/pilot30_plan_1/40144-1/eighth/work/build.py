from brickagent import Assembly, ID, at, spin


def build():
    model = Assembly('compact_store')
    front = model.add('3795', color='white', pose=at(z=-1))
    rear = model.add('3020', color='white', pose=at(z=1))

    posts = []
    for x in (-30, 30):
        posts.append(model.attach('3005', to=front.stud.near((x, 0, -10)),
                                  by=('hole', 0), orient=ID, color='yellow'))
    facade = model.attach('30414', to=posts[0].stud[0], by=('hole', 0),
                          orient=ID, color='blue')
    upper = model.attach('30414', to=facade.stud[0], by=('hole', 0),
                         orient=ID, color='blue')

    wall_tops = []
    for z in (10, 30):
        low = model.attach('3010', to=rear.stud.near((-30, 0, z)),
                           by=('hole', 0), orient=ID, color='white')
        high = model.attach('3010', to=low.stud[0], by=('hole', 0),
                            orient=ID, color='white')
        wall_tops.append(high)
    blue_top = model.attach('3001', to=wall_tops[0].stud[0],
                            by=('hole', 0), orient=ID, color='blue')
    # The broad roof tile ties the facade and rear volume together.
    model.attach('87079', to=upper.stud[0], by=('hole', 0),
                 orient=ID, color='blue')
    model.attach('2431', to=blue_top.stud[1], by=('hole', 0),
                 orient=ID, color='blue')

    facing_front = spin((1, 0, 0), 90)
    model.attach('2431', to=facade.open[0], by=('hole', 0),
                 orient=facing_front, color='yellow')
    model.attach('3069b', to=upper.open[1], by=('hole', 0),
                 orient=facing_front, color='red')
    for x in (-50, 50):
        model.attach('59900', to=front.stud.near((x, 0, -30)),
                     by=('tube', 0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
