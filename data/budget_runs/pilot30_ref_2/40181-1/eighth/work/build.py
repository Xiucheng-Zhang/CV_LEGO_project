"""A fourteen-piece interpretation of the Bricktober pizza shop."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Pizza shop')
    base = model.add('3036', color='black', pose=spin(UP, 90))
    # Broad masonry walls provide the lower storey.
    front = model.attach('15533', to=base.stud.near((-30, 0, -10)),
                         by=('hole', 0), orient=ID, color='medium nougat')
    rear = model.attach('15533', to=base.stud.near((-30, 0, 30)),
                        by=('hole', 0), orient=ID, color='medium nougat')
    floor = model.attach('3795', to=rear.stud[0], by=('hole', 3),
                         orient=ID, color='light bluish grey')
    # The tall sides frame the pizza sign and support the flat roof.
    upper = []
    for x in (-50, 50):
        wall = model.attach('98283', to=floor.stud.near((x, -32, 10)),
                            by=('hole', 0), orient=spin(UP, 90),
                            color='medium nougat')
        wall = model.attach('98283', to=wall.stud[1],
                            by=('hole', 0 if x < 0 else 1),
                            orient=ID, color='medium nougat')
        upper.append(wall)
    model.attach('3795', to=upper[0].stud[0], by=('hole', 1),
                 orient=ID, color='light bluish grey')
    sign = model.attach('11211', to=floor.stud.near((-10, -32, 10)),
                        by=('hole', 0), orient=ID, color='red')
    model.attach('4150p02', to=sign.open[0], by=('hole', 0),
                 orient=spin((1, 0, 0), 90), color='yellow')
    for index, color in enumerate(('green', 'white', 'red')):
        model.attach('11477', to=front.stud[index], by=('hole', 0),
                     orient=ID, color=color)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
