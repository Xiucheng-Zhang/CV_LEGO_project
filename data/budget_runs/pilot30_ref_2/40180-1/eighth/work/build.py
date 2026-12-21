from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Miniature Bricktober Theater')
    turn = spin(UP, 90)

    # Two paving slabs form a compact four-by-four-stud site.
    left = model.add('3020', color='light bluish grey', pose=move(-20, 0, 0) @ turn)
    right = model.add('3020', color='light bluish grey', pose=move(20, 0, 0) @ turn)
    front = model.attach('3622', to=left.stud.near((-30, 0, 10)),
                         by=('hole', 0), orient=ID, color='dark bluish grey')
    rear = model.attach('3622', to=left.stud.near((-10, 0, 30)),
                        by=('hole', 0), orient=ID, color='dark bluish grey')

    # Masonry on each side rises two storeys above the grey foundation.
    for x, support in [(-30, front), (30, rear)]:
        target = support.stud.near((x, -24, 20))
        source_index = 0 if x == -30 else 1
        wall = model.attach('98283', to=target, by=('hole', source_index),
                            orient=turn, color='dark tan')
        model.attach('98283', to=wall.stud[0], by=('hole', 0),
                     orient=turn, color='dark tan')

    post = model.attach('98283', to=front.stud.near((-10, -24, 10)),
                        by=('hole', 0), orient=ID, color='dark tan')
    post = model.attach('87087', to=post.stud[0], by=('hole', 0),
                        orient=ID, color='white')
    # The white cornice ties the sides together and supports the blue roof.
    cornice = model.attach('3710', to=post.stud[0], by=('hole', 1),
                           orient=ID, color='white')
    model.attach('87079', to=cornice.stud[0], by=('hole', 0),
                 orient=ID, color='dark blue')

    # Vertical cinema sign, with its original translucent yellow lamps.
    sign_pose = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    sign = model.attach('3710', to=post.open[0], by=('hole', 3),
                        orient=sign_pose, color='white')
    for i in range(3):
        model.attach('6141', to=sign.stud[i], by=('tube', 0),
                     orient=sign_pose, color='trans yellow')
    model.attach('3069b', to=right.stud.near((10, 0, -10)),
                 by=('hole', 2), orient=turn, color='red')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
