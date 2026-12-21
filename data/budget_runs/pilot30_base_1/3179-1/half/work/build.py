"""A 52-piece repair truck retaining the cab, cupboards and bucket boom."""
from brickagent import Assembly, Pose


def build():
    model = Assembly('Reduced repair truck')
    I = (1,0,0, 0,1,0, 0,0,1)
    R = (0,0,-1, 0,1,0, 1,0,0)
    L = (0,0,1, 0,1,0, -1,0,0)
    B = (-1,0,0, 0,1,0, 0,0,-1)
    F = (1,0,0, 0,0,-1, 0,1,0)
    def add(stem, color, x,y,z, rot=I):
        return model.add(stem, color=color, pose=Pose(rot=rot,t=(x,y,z)))

    # Narrow chassis ties all four wheel holders to the wide vehicle floor.
    add('2445',72,0,0,0,R)
    for z in (-80,80):
        for side in (-1,1):
            add('4488',0,side*20,-8,z, B if side<0 else I)
            add('6014a',71,side*50,-3,z,L if side<0 else R)
            add('6015',256,side*56,-3,z,L if side<0 else R)
    add('3029',71,0,-16,0,R)
    for z in (-80,80):
        for side in (-1,1):
            add('50745',72,side*40,-40,z,L if side<0 else R)

    # Front crossmember doubles as the grille mounting brick.
    add('30414',0,0,-40,-110)
    add('3795',14,0,-48,-100)
    add('3033',72,0,-48,60,R)

    # The full-width windscreen and curved roof preserve the cab silhouette.
    for x in (-40,0,40):
        add('3039',14,x,-72,-110)
    add('3821',14,-50,-72,-90)
    add('3822',14,50,-72,-90)
    for x in (-50,50):
        add('3004',14,x,-72,-20,R)
        add('3245a',14,x,-120,-20,R)
    add('3003',14,0,-72,-20)
    add('3010',14,0,-96,-10)
    add('4176',40,0,-120,-90)
    add('52031',14,0,-136,-30)
    add('3666',15,0,-128,-10)
    for x in (-40,40):
        add('3069b',57,x,-136,-10)

    # Two closed storage cupboards and their long yellow caps.
    for z in (70,130):
        add('4532',71,-40,-96,z,L)
        add('4533',15,-57,-92,z+24,B)
    for x in (-50,-30):
        add('6636',14,x,-104,100,L)

    # A stud-mounted boom eliminates the original multi-part pivot pedestal.
    add('3002',71,20,-72,50,R)
    add('3010',14,30,-96,60,R)
    add('30388',71,30,-120,100,R)
    add('30386',71,30,-80,180,(0,0,-1, 1,0,0, 0,-1,0))
    add('51858',15,30,-20,200,B)

    # Wide yellow front fascia, grey grille and paired clear lamps.
    add('3795',14,0,-20,-128,F)
    add('2431',72,0,-30,-136,(-1,0,0, 0,0,1, 0,1,0))
    add('54200',47,-50,-30,-128,(0,0,1, 1,0,0, 0,1,0))
    add('54200',47,50,-30,-128,(0,0,-1, -1,0,0, 0,1,0))
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
