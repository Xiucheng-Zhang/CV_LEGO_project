from brickagent import Assembly, ID, UP, spin


def build():
    """Build an 18-piece Spy-Trak using only the original inventory."""
    model = Assembly('Spy-Trak compact')
    # A longitudinal spine joins the two wheel stations.
    spine = model.add('3034', pose=spin(UP, 90), color='black')
    front = model.attach('2419', to=spine.stud.near((-10, 0, -70)), by=('hole', 5), orient=ID, color='blue')
    rear = model.attach('3021', to=spine.stud.near((10, 0, 70)), by=('hole', 0), orient=spin(UP,90), color='black')
    for side in [-1, 1]:
        mount = model.attach('2444', to=front.stud.near((side*50, -8, -70)), by=('hole', 1 if side==1 else 0), orient=ID if side==1 else spin(UP,180), color='black')
        pin = model.attach('3673', to=mount.socket[0], by=('pin',0), orient=ID if side==1 else spin(UP,180), color='light grey')
        model.attach('2515a', to=pin.pin[1], by=('socket',0), orient=spin(UP,side*90), color='black')
    # One shared rear axle saves two individual wheel carriers.
    bearing = model.attach('3700', to=rear.stud.near((10, -8, 90)), by=('hole', 2), orient=spin(UP, -90), color='black')
    axle = model.attach('3707', to=bearing.socket[0], by=('axle', 0), orient=ID, slide=10, color='black')
    for side in [-1, 1]:
        model.attach('2515a', to=axle.axle[0], by=('socket', 0), orient=spin(UP, side*90), slide=-side*83, color='black')
    window = model.attach('4033', to=front.stud.near((-30,-8,-90)), by=('hole',0), orient=ID, color='blue')
    hinge = model.attach('4315', to=window.open[0], by=('hole',0), orient=ID, color='black')
    model.attach('2507', to=hinge.hinge[0], by=('hinge',0), orient=ID, color='trans red')
    panel = model.attach('2362ap53', to=rear.stud.near((-10,-8,110)), by=('hole',0), orient=ID, color='black')
    model.attach('3001', to=panel.stud[0], by=('hole',1), orient=spin(UP,90), color='blue')
    # The axle centers differ by 16 LDU over a 160 LDU wheelbase.
    # Pitch the complete rigid model so all four wheels share the ground.
    scene = Assembly('Spy-Trak 18')
    scene.add(model, pose=spin((1, 0, 0), -5.7105931375))
    return scene


if __name__ == '__main__':
    from brickagent import check
    check(build())
