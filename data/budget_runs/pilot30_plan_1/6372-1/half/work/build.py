"""A compact, open-backed town house preserving the original scene."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Garden town house')
    def put(part, color, x, y, z, turn=0):
        return m.add(part, color=color, pose=move(x, y, z) @ spin(UP, turn))
    base = put('3857', 'green', 0, 0, 0)
    # Black plinth and long blue walls surrounding the two tall windows.
    for x in (-110, 70):
        put('3622', 'black', x, -24, 30, 90)
        for level in range(5):
            put('3008' if level < 2 else '3009', 'blue', x,
                -48-24*level, 80 if level < 2 else 60, 90)
    put('3009', 'black', -40, -24, 10)
    put('3004', 'black', 40, -24, 10)
    for x in (-60, 20):
        put('4347c01', 'yellow', x, -144, 10)
    put('3028', 'blue', -20, -152, 60)
    # Lower awning, dormer, and ascending courses of the main roof.
    for x in (-60, 20):
        put('3297', 'red', x, -176, 10)
    for x in (-120, 80):
        for y, z in ((-176, 10), (-200, 50)):
            put('3298', 'red', x, y, z)
    for x in (-60, -20, 20):
        put('3081bc01', 'yellow', x, -200, 50)
    for x in (-90, 50):
        for y in (-176, -200):
            put('3005', 'blue', x, y, 50)
    for x in (-110, 70):
        put('3010', 'blue', x, -176, 100, 90)
        put('3622', 'blue', x, -200, 110, 90)
        put('3005', 'blue', x, -224, 130)
    for y, z in ((-224, 90), (-248, 130)):
        for x in (-100, -20, 60):
            put('3297', 'red', x, y, z)
    for x in (-100, -20):
        put('3299', 'red', x, -272, 140)
    put('3300', 'red', 40, -272, 140)
    # Exterior chimney: broad foot, narrow shaft, and two flue pots.
    for i, p in enumerate(('3003', '3003', '3002', '3622', '3622',
                            '3004', '3004', '3004', '3004', '3004')):
        put(p, 'red', 130 if p in ('3002','3622') else 120, -24*(i+1), 120 if p in ('3002','3003') else 110)
    put('3038', 'red', 130, -264, 110)
    for x in (110, 130):
        put('3062b', 'black', x, -288, 110)
    # Single-story entrance wing.
    put('3004', 'blue', -280, -24, 10)
    put('3010', 'black', -200, -24, 10)
    put('3004', 'blue', -140, -24, 10)
    for y in (-48, -72, -96, -120, -144):
        put('3622', 'blue', -270, y, 10)
        put('3004', 'blue', -140, y, 10)
    put('3861c', 'yellow', -170, -144, 10, 90)
    for y in (-24, -48, -72, -96, -120, -144):
        put('3622', 'blue', -290, y, 50, 90)
    put('3033', 'red', -240, -160, 60)
    # The lamp projects from the wall using a small black ledge.
    put('3623', 'black', -270, -152, -10, 90)
    put('3062b', 'trans yellow', -270, -176, -30)
    put('3024', 'black', -270, -184, -30)
    # Low blue garden boundary and parasol.
    put('3009', 'blue', 180, -24, 150)
    put('3010', 'blue', 280, -24, 150)
    put('3010', 'blue', 160, -48, 150)
    put('3010', 'blue', 240, -48, 150)
    put('3004', 'blue', 300, -48, 150)
    pole = put('3957a', 'light grey', 290, -56, 150)
    m.attach('3960p04', to=pole.bar[0], by=('cross', 0),
             orient=ID, slide=40, color='white')
    # Garden dining furniture, attached to the lawn.
    foot = put('3003', 'white', 200, -24, 20)
    m.attach('3031', to=foot.stud[0], by=('hole', 5), orient=ID, color='white')
    put('4079', 'white', 280, -8, -20, 90)
    put('4079', 'white', 180, -8, 80, -90)
    # Six leafy plants retain the original garden border.
    for x, z in ((-290,-70),(-90,-90),(-10,-90),
                 (70,-90),(190,-110),(270,-110)):
        m.attach('3741a', to=base.stud.near((x,0,z)),
                         by=('tube',0), orient=ID, color='green')
    put('3022', 'black', -260, -8, -120)
    box = put('4345ap03', 'yellow', -260, -56, -120)
    m.attach('4346p03', to=box.hinge[0], by=('hinge',0), orient=ID, color='yellow')
    # Open-backed interior: a stove downstairs and two beds upstairs.
    stove = put('3001', 'white', -240, -24, 100, 90)
    m.attach('3068bd01', to=stove.stud[0], by=('hole',0), orient=spin(UP,90), color='white')
    for x in (-60, 20):
        bed = put('3795', 'white', x, -160, 120, 90)
        m.attach('3023b', to=bed.stud[10], by=('hole',1), orient=ID, color='white')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
