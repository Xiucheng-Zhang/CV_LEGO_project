"""Seventeen-piece miniature of the Bricktober theater."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('compact_theater')
    base = model.add('3036', color='black', pose=move(-10, 0, -10) @ spin(UP, 90))

    def on(part, support, point, color, orient=ID, hole=0):
        return model.attach(part, to=support.stud.near(point), by=('hole', hole),
                            orient=orient, color=color)

    # Gray side walls and clear entrance/rear windows form the ground floor.
    left = on('3622', base, (-40, 0, 40), 'dark bluish grey', spin(UP, -90))
    right = on('3622', base, (20, 0, 40), 'dark bluish grey', spin(UP, -90))
    front = on('3065', base, (-20, 0, 0), 'trans clear')
    rear = on('3065', base, (-20, 0, 40), 'trans clear')

    # Masonry lintels bridge the windows; the roof closes both side openings.
    front_left = on('98283', left, (-40, -24, 0), 'dark tan')
    front_right = on('98283', front, (0, -24, 0), 'dark tan')
    back_left = on('98283', left, (-40, -24, 40), 'dark tan')
    on('98283', rear, (0, -24, 40), 'dark tan')

    roof = on('3710', front_left, (-40, -48, 0), 'dark blue')
    on('87079', back_left, (-40, -48, 40), 'dark blue', hole=1)
    # The upright marquee retains the theater's characteristic yellow lamps.
    sign_support = on('87087', roof, (0, -56, 0), 'white')
    face_orientation = spin((0, 0, 1), 90) @ spin((1, 0, 0), 90)
    sign = model.attach('3710', to=sign_support.open[0], by=('hole', 1),
                        orient=face_orientation, color='white')
    for i in range(3):
        model.attach('6141', to=sign.stud[i], by=('tube', 0), color='trans yellow')
    on('3069b', base, (0, 0, -40), 'red', spin(UP, 90))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
