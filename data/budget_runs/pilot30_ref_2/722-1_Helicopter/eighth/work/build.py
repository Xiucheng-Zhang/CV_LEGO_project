"""A compact, fifteen-piece interpretation of the red helicopter."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Red helicopter')
    # Two long runners support a broad cabin floor.
    left = model.add('3008', pose=move(-20, 8, -50), color='red')
    right = model.add('3008', pose=move(-20, 8, 50), color='red')
    floor = model.attach('3036', to=left.stud[1], by=('hole', 0), orient=ID, color='red')
    # The steep clear slopes make a full-width windscreen.
    facing_front = spin(UP, -90)
    for z in (-40, 0, 40):
        glass = model.attach('3678a', to=floor.stud.near((-50, 0, z + 10)),
                             by=('hole', 0), orient=facing_front, color='trans clear')
    lower = model.attach('3001', to=floor.stud.near((30, 0, 30)),
                         by=('hole', 0), orient=facing_front, color='red')
    upper = model.attach('3001', to=lower.stud[0], by=('hole', 0), orient=facing_front, color='red')
    boom = model.attach('3008', to=upper.stud.near((50, -48, 10)), by=('hole', 0), orient=ID, color='red')
    model.attach('3939', to=glass.stud[0], by=('hole', 0),
                 orient=facing_front, color='trans clear')
    rotor = model.attach('3461', to=boom.stud[0], by=('hole', 9), orient=spin(UP, 30), color='yellow')
    model.attach('3460', to=rotor.stud[0], by=('hole', 7), orient=spin(UP, 30), color='red')
    model.attach('3460', to=rotor.stud[7], by=('hole', 0), orient=spin(UP, 30), color='red')
    tail = model.attach('3298', to=boom.stud[7], by=('hole', 1), orient=spin(UP, -90), color='red')
    model.attach('3461', to=tail.stud[0], by=('hole', 9), orient=ID, color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
