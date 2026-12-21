from brickagent import Assembly, ID, Pose, move, spin, UP


def build():
    model = Assembly('Galactic Peace Keeper - compact construction')
    def add(stem, color, xyz, orient=ID):
        return model.add(stem, color=color, pose=move(*xyz) @ orient)
    turn = spin(UP, 90)
    reverse = spin(UP, 180)
    # Long spine and broad inverted hull shoulders.
    add('3034', 'blue', (0, 0, -2), turn)
    add('4854', 'blue', (0, -24, -22), turn)
    add('4854', 'blue', (0, -24, 78), turn)
    add('3747a', 'blue', (0, -24, -72))
    add('4856', 'black', (0, -48, -132), reverse)
    add('4859', 'black', (0, -56, -202))
    # Two long plates carry the blue outriggers and cockpit.
    add('3666', 'black', (-80, -32, 8))
    add('3666', 'black', (80, -32, 8))
    left = add('2450', 'blue', (-130, -40, 28), turn)
    right = add('2450', 'blue', (130, -40, 28), reverse)
    for wing, x in [(left, -150), (right, 150)]:
        model.attach('4589', to=wing.stud.near((x,-40,48)), by=('tube',0), orient=ID, color='trans red')
    # Cockpit support and original hinged canopy.
    add('3001', 'black', (0, -56, 18))
    add('3004', 'blue', (0, -80, 8))
    add('3004', 'blue', (0, -104, 8))
    roof = add('4315', 'blue', (0, -112, 8))
    model.attach('2507', to=roof.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    # Large printed fairings, supported directly from the aft crossmember.
    add('3460', 'black', (0, -40, 68))
    for x, stem, rot in [(-70, '2468p53', (-1,0,0,0,0,1,0,1,0)),
                         (70, '2468p54', (0,0,-1,-1,0,0,0,1,0))]:
        holder = add('4070', 'blue', (x, -64, 68))
        model.attach(stem, to=holder.open[0], by=('hole',0), orient=Pose(rot=rot), color='black')
    # Upright rear police enclosure, with a red rear window.
    add('3020', 'black', (0,-32,78))
    add('3020', 'black', (0,-32,118))
    add('2362ap53', 'black', (-30,-104,98), turn)
    add('2362ap54', 'black', (30,-104,98), spin(UP,-90))
    window = add('4033','blue',(0,-104,128))
    model.attach('3855b', to=window.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    # Retain the printed control slope inside the transparent cockpit.
    add('3039p23', 'blue', (0, -56, -92), reverse)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
