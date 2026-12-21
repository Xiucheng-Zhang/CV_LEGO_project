"""A compact Bricktober theater with its illuminated Art Deco sign."""
from brickagent import Assembly, Pose, ID, UP, move, spin


def build():
    model = Assembly('Bricktober theater — reduced')
    def put(part, color, x, y, z, turn=0):
        return model.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))

    # The original six-by-eight footprint and entrance garden.
    put('3036', 'black', -10, 0, -10, 90)
    for x in (-20, 0):
        put('3069b', 'red', x, -8, -30, 90)
    for x in (-50, 30):
        put('3023b', 'green', x, -8, -80)
    for x in (-40, 20):
        pot = put('6141', 'dark purple', x, -8, -40)
        model.attach('33291', color='bright green', to=pot.stud[0], by=('tube', 0), orient=spin(UP, 45))
    post = put('64644', 'black', -60, -48, -80)
    board = model.attach('6019', color='black', to=post.bar[0], by=('clip', 0), orient=Pose((0,0,1,1,0,0,0,1,0)))
    model.attach('3070b', color='white', to=board.stud[0], by=('hole', 0))

    # Ground floor: glass entry and dark masonry plinth.
    for x in (-40, 20):
        put('3622', 'dark bluish grey', x, -24, 60)
    for x in (-60, 40):
        put('32000', 'dark bluish grey', x, -24, 30, 90)
    for x in (-50, 30):
        put('3065', 'trans clear', x, -24, 0)
    for x in (-40, 20):
        put('3005', 'trans clear', x, -24, -20)
    for x in (-60, 40):
        put('3710', 'dark blue', x, -32, 10, 90)
    put('3666', 'dark blue', -10, -32, 60)

    # Solid middle story replaces the original numerous tiny window plates.
    for x in (-30, 10):
        put('98283', 'dark tan', x, -56, 60)
    for x in (-60, 40):
        for z in (10, 50):
            put('98283', 'dark tan', x, -56, z, 90)
        holder = put('4070', 'tan', x, -56, -20)
        lamp = model.attach('4599b', color='black', to=holder.open[0], by=('post', 0),
                            orient=spin((0, 0, 1), -135 if x < 0 else 135))
        model.attach('6141', color='trans clear', to=lamp.tube[0], by=('stud', 0),
                     orient=spin((0, 0, 1), -135 if x < 0 else 135))
    put('3020', 'light bluish grey', -10, -32, -30)
    put('3710', 'white', -10, -40, -20)
    put('2431', 'light bluish grey', -10, -40, -40)
    pedestal = put('3794b', 'medium blue', -10, -48, -20)

    # Roof terrace and glazed upper story.
    for x in (-50, -10, 30):
        put('3020', 'light bluish grey', x, -64, 30, 90)
    for x in (-50, 30):
        put('3023b', 'dark tan', x, -64, -20)
        put('98283', 'dark tan', x, -88, -20)
    for x in (-50, -10, 30):
        put('98283', 'dark tan', x, -88, 40)
    for x in (-60, 40):
        put('3065', 'trans clear', x, -88, 10, 90)
    for x in (-50, 30):
        put('87079', 'dark blue', x, -96, 10, 90)
    put('3068b', 'dark blue', -10, -96, 30)

    # Blue tower, curved white crown, and the four-light vertical sign.
    # The crown connects the blue tower to the white sign column.
    put('3004', 'medium blue', -10, -112, 0)
    put('3023b', 'light bluish grey', -10, -120, 0)
    put('3794b', 'medium blue', -10, -128, 0)
    lower = model.attach('87087', color='white', to=pedestal.open[0], by=('hole', 0), orient=ID)
    spacer = model.attach('3024', color='white', to=lower.stud[0], by=('hole', 0), orient=ID)
    spacer = model.attach('3024', color='white', to=spacer.stud[0], by=('hole', 0), orient=ID)
    upper = model.attach('87087', color='white', to=spacer.stud[0], by=('hole', 0), orient=ID)
    crown = put('6091', 'white', -10, -144, 0)
    model.attach('3070b', color='white', to=crown.stud[0], by=('hole', 0), orient=ID)
    sign = model.attach('3710', color='white', to=lower.open[0], by=('hole', 3), orient=Pose((0,0,1,1,0,0,0,1,0)))
    for stud in sign.stud:
        model.attach('6141', color='trans yellow', to=stud, by=('tube', 0))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
