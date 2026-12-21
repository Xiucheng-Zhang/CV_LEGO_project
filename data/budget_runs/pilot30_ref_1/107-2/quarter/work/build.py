"""A compact mail tractor-trailer built from the original inventory."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    model = Assembly('Mail tractor-trailer')
    def add(part, x, y, z, color, orient=ID):
        return model.add(part, color=color, pose=move(x, y, z) @ orient)
    along = spin(UP, 90)
    # Two longitudinal chassis rails, joined above their meeting point.
    add('3034', 0, -8, 80, 'black', along)
    add('3034', 0, -8, 280, 'black', along)
    add('3020', 0, -16, 180, 'black', along)
    for z in (20, 100, 300):
        axle = add('4600', 0, 0, z, 'light grey')
        for side in range(2):
            rim = model.attach('4624', to=axle.hinge[side], by=('hinge', 0), color='light grey')
            add('4084', -30 if side == 0 else 30, 5, z, 'black', spin(UP, -90 if side == 0 else 90))
    # Red bonnet, clear screen and the original hinged white cab roof.
    add('3032', 0, -40, 20, 'red', along)
    add('3002', 0, -32, 10, 'red', along)
    add('4175', 0, -48, -30, 'light grey')
    add('3823', 0, -88, 30, 'trans clear')
    holder = add('4214', 0, -88, 70, 'white')
    model.attach('4213', to=holder.hinge[0], by=('hinge', 0), orient=ID, color='white')
    # Large side panels replace the original many courses of wall bricks.
    frame = add('3853', 0, -80, 350, 'white', spin(UP,180))
    for x, angle, tilt in ((30,-90,-90), (-30,90,90)):
        bracket = add('4070', x, -104, 330, 'black', spin(UP,angle))
        panel_orient = along @ spin((1,0,0),tilt)
        # Select the upper row near the back of the panel.
        panel_hole = 44 if x > 0 else 47
        model.attach('3029', to=bracket.hole[0], by=('stud',panel_hole), orient=panel_orient, color='white')
    add('3008', -10, -104, 280, 'white', along)
    add('3032', 0, -112, 280, 'white', along)
    add('3031', 0, -112, 180, 'white')
    for h, angle in ((0, -90), (5, 90)):
        model.attach('3856', to=frame.hinge[h], by=('hinge',0), orient=spin(UP, angle), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
