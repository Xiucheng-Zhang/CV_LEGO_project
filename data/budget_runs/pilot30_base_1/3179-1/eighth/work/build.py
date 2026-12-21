"""Thirteen-piece silhouette of the original yellow repair truck."""
from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('Compact repair truck')
    deck = model.add('3033', color='dark bluish grey', pose=spin(UP, 90))
    for side in (-1, 1):
        for z in (-60, 60):
            model.attach('50745', to=deck.hole.near((side*50,8,z-10*side)),
                         by=('stud',0), orient=spin(UP,90*side), color='dark bluish grey')
    wind = model.attach('4176',to=deck.stud.near((-50,0,-70)),
                        by=('hole',0),orient=ID,color='trans brown')
    model.attach('52031',to=wind.open[1],by=('hole',7),orient=ID,color='yellow')
    for x in (-50,50):
        model.attach('3245a',to=deck.stud.near((x,0,-10)),by=('hole',0),
                     orient=spin(UP,90),color='yellow')
    for x in (-20, 20):
        model.attach('3039', to=deck.stud.near((x-10, 0, -90)),
                     by=('hole', 1), orient=ID, color='yellow')
    boom = model.attach('30388',to=deck.stud.near((10,0,10)),by=('hole',0),
                        orient=spin(UP,90),color='light bluish grey')
    model.attach('51858',to=boom.hinge[0],by=('hinge',0),orient=spin(UP,180),color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
