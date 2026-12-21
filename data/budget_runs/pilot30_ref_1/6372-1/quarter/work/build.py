"""A reduced Town House: broad windows, stepped roof and a garden terrace."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Town House — reduced')

    def put(stem, color, x, y, z, turn=0):
        return model.add(stem, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    put('3857', 'green', -3, 24, -2)

    # The tall glazed panels replace most of the front-wall masonry.
    for x in (-63, 17):
        put('4347c01', 'yellow', x, -96, 8)
    for x in (-113, 67):
        for layer, (stem, z) in enumerate([
                ('3008', 78), ('3008', 78), ('3009', 58),
                ('3009', 58), ('3622', 28)]):
            put(stem, 'blue', x, -24 * layer, z, 90)
    put('3028', 'blue', -23, -104, 78)
    for x in (-63, 17):
        put('3297', 'red', x, -120, 8)

    # Dormer glazing and the blue cheeks that carry the roof edges.
    for x in (-63, -23, 17):
        put('3081bc01', 'yellow', x, -152, 48)
    for x in (-113, 67):
        for y in (-128, -152):
            put('3622', 'blue', x, y, 28, 90)

    # Three continuous roof courses, each stepping two studs toward the back.
    for row in range(3):
        for x in (-103, -23, 57):
            put('3297', 'red', x, -176 - 24 * row, 48 + 40 * row)

    # Chimney at the right-hand edge of the roof.
    for y in (-248, -272):
        put('3003', 'red', 77, y, 118)
    put('3002', 'red', 67, -296, 118)
    for z in (108, 128):
        put('3062b', 'black', 87, -320, z)

    # Low kitchen annex, with the original yellow door and broad red roof.
    for y in (0, -24, -48, -72, -96):
        put('3010', 'blue', -293, y, 98, 90)
    put('3861c', 'yellow', -213, -96, 68, 90)
    put('3033', 'red', -243, -104, 98)

    # Patio boundary, table, a seat and the striped parasol.
    for x in (137, 257):
        put('3009', 'blue', x, 0, 148)
    fence = put('3009', 'blue', 257, -24, 148)
    pole = model.attach('3957a', color='light grey',
                        to=fence.stud.near((287, -24, 148)),
                        by=('tube', 0), orient=ID)
    model.attach('3960p04', color='white', to=pole.bar[0],
                 by=('cross', 0), orient=ID, slide=40)
    put('3003', 'white', 197, 0, -2)
    put('3031', 'white', 197, -8, -2)
    put('4079', 'white', 277, 16, -2, -90)
    put('3022', 'black', -263, 16, -122)
    box = put('4345ap03', 'yellow', -263, -32, -122, 180)
    model.attach('4346p03', color='yellow', to=box.hinge[0],
                 by=('hinge', 0), orient=spin(UP, 180))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
