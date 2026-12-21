from brickagent import Assembly, ID, UP, move, spin


def build():
    """Build a connected 35-piece Spy-Trak using the original inventory."""
    m = Assembly('Spy Trak reduced')
    # A central beam joins the two broad axle platforms.
    m.add('3034', pose=spin(UP, 90), color='black')
    for z, col in [(-100, 'black'), (100, 'blue')]:
        m.add('3032', pose=move(0, -8, z), color=col)
        for side in [-1, 1]:
            orient = ID if side == 1 else spin(UP, 180)
            mount = m.add('2444', pose=move(side*60, 0, z) @ orient, color='black' if z < 0 else 'blue')
            pin = m.attach('3673', to=mount.socket[0], by=('pin', 0), orient=orient, color='light grey')
            m.attach('2515a', to=pin.pin[1], by=('socket', 0), orient=spin(UP, 90*side), color='black')
    # Raised blue cockpit bulkhead carries the long red windscreen.
    m.add('4033', pose=move(0, -80, -70), color='blue')
    m.add('3037', pose=move(0, -104, -90) @ spin(UP, 180), color='blue')
    hinge = m.add('4315', pose=move(0, -112, -90), color='black')
    m.attach('2507', to=hinge.hinge[0], by=('hinge', 0), orient=ID, color='trans red')
    m.add('3039', pose=move(0, -32, -130), color='black')
    m.add('3023b', pose=move(0, -40, -130), color='blue')
    m.add('4732', pose=move(0, -48, -200), color='black')
    m.add('4859', pose=move(0, -56, -280), color='black')
    # Horizontal police compartment, mounted through its original roof hinge.
    rear_orient = spin((1, 0, 0), 90) @ spin(UP, 180)
    latch = m.add('4625', pose=move(0, -16, 90), color='blue')
    m.attach('4857', to=latch.hinge[0], by=('hinge', 0), orient=rear_orient, color='blue')
    for side, stem in [(-1, '2362ap53'), (1, '2362ap54')]:
        panel_rot = spin((0, 0, 1), side*90) @ spin((1, 0, 0), 90)
        m.add(stem, pose=move(side*30, -56, 84) @ panel_rot, color='black')
        m.add('3004', pose=move(side*30, -56, 156) @ panel_rot, color='blue')
    rear = m.add('4854', pose=move(0, -56, 164) @ rear_orient, color='blue')
    for x in [-10, 10]:
        m.attach('6141', to=rear.open.near((x, -86, 164)), by=('tube', 0), orient=rear_orient, color='trans red')
    # Printed sloping center console.
    m.add('3001', pose=move(0, -24, 0), color='blue')
    for side in [-1, 1]:
        m.add('3298p53', pose=move(side*10, -48, 0) @ spin(UP, side*90), color='black')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
