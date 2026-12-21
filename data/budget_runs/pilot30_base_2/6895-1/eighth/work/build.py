"""Eighteen-piece Spy-Trak with its original wheels and red canopy."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Spy-Trak compact')
    # A longitudinal spine joins two broad axle platforms.
    model.add('3032', pose=spin(UP, 90), color='blue')
    front = model.add('3032', pose=move(0, -8, -80) @ spin(UP, 90), color='black')
    rear = model.add('3034', pose=move(0, -8, 60), color='black')
    bearing = model.add('3700', pose=move(-10, 0, -100) @ spin(UP, 90), color='black')
    axle = model.attach('3707', to=bearing.socket[0], by=('axle', 0),
                        orient=ID, slide=10, color='black')
    for side in (-1, 1):
        model.attach('2515a', to=axle.axle[0], by=('socket', 0),
                     orient=spin(UP, -90 * side), slide=-71 * side, color='black')
        mount = model.add('2458', pose=move(70 * side, 0, 60) @ spin(UP, 90 * side), color='black')
        model.attach('2515a', to=mount.pin[0], by=('socket', 0),
                     orient=spin(UP, 90 * side), color='black')
    model.add('3001', pose=move(0, -32, -60), color='blue')
    model.add('3037', pose=move(0, -56, -70) @ spin(UP, 180), color='blue')
    hinge = model.add('4315', pose=move(0, -64, -70), color='black')
    model.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    for side, stem in ((-1, '2362ap53'), (1, '2362ap54')):
        model.add(stem, pose=move(30 * side, -80, 60) @ spin(UP, -90 * side), color='black')
    model.add('4857', pose=move(0, -88, 60), color='blue')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
