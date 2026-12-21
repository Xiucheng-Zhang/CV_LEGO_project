"""A reduced Blacktron Aerial Intruder, using the original inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Aerial Intruder — 29 pieces')
    def add(part, xyz, rot=ID, color='black'):
        return model.add(part, pose=move(*xyz) @ rot, color=color)
    ry = spin(UP, -90)
    base = add('3036', (0, 0, 0))
    deck = add('3029', (0, 8, -140), ry)
    for z in (-30, 50):
        add('2465', (0, -24, z))
    for s in (-1, 1):
        wing = add('3934' if s == -1 else '3933', (s*140, -32, 0), spin(UP, s*90))
        pod = add('2434', (s*200, -80, -40), ry)
        for side in (-1, 1):
            # Same sideways canopy hinge geometry as the full-size ship.
            hrot = Pose(rot=(0, -side, 0, -side, 0, 0, 0, 0, -1))
            hinge = add('3937', (s*200 + side*44, -60, -70), hrot)
            crot = Pose(rot=(0, -side, 0, side, 0, 0, 0, 0, 1))
            model.attach('2418a', to=hinge.hinge[0], by=('hinge',0), orient=crot, color='trans neon green')
        # Lateral engine booms use the large inclined stanchions sideways.
        boom = add('4476', (s*340, -60, 40), spin((0,0,1), s*90))
        model.attach('4591', to=boom.open[0], by=('hole',0), orient=spin((0,0,1),s*90), color='white')
    rear = add('2443', (0, -96, 50), spin(UP,180))
    model.attach('2418a', to=rear.hinge[4], by=('hinge',0), orient=Pose(rot=(-1,0,0,0,0,-1,0,-1,0)), color='trans neon green')
    # A single articulated connection carries the large printed cockpit shell.
    lower = model.attach('4275b', to=rear.open[0], by=('hole',0), orient=ry, color='white')
    tilt = spin((1,0,0), -45)
    upper = model.attach('4276b', to=lower.hinge[0], by=('hinge',0), orient=tilt @ spin(UP,90), color='black')
    canopy = model.attach('2408p01', to=upper.open[0], by=('hole',10), orient=tilt, color='trans neon green')
    pedestal = model.attach('3004', to=canopy.stud[7], by=('hole',0), orient=tilt, color='white')
    dish_lower = model.attach('4275b', to=pedestal.stud[0], by=('hole',0), orient=tilt @ ry, color='white')
    dish_upper = model.attach('4276b', to=dish_lower.hinge[0], by=('hinge',0), orient=spin(UP,90), color='black')
    model.attach('4285a', to=dish_upper.open[0], by=('hole',0), orient=ID, color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
