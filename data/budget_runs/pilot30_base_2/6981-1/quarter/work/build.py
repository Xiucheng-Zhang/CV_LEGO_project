"""A reduced Aerial Intruder, retaining its five octagonal windows."""
from brickagent import Assembly, ID, UP, move, spin


def build():
    m = Assembly('Aerial Intruder - reduced')
    ry = spin(UP, 90)
    rx = lambda a: spin((1, 0, 0), a)
    rz = lambda a: spin((0, 0, 1), a)
    def put(p, x, y, z, c='black', r=ID):
        return m.add(p, pose=move(x, y, z) @ r, color=c)

    base = put('3036', 0, 0, 0)
    for s in [-1, 1]:
        put('2465', s*70, -24, -100, r=ry)
        wing = put('3933' if s == 1 else '3934', s*140, -32, -40,
                   r=spin(UP, -s*90))
        pod = put('2434', s*200, -80, -80, r=ry)
        # Side-facing hinges support the two halves of each octagonal pod.
        for side in [-1, 1]:
            orient = rz(90*side) @ spin(UP, 180)
            hinge = put('3937', s*200+side*44, -60, -110, r=orient)
            dome_rot = rz(90*side)
            m.attach('2418a', to=hinge.hinge[0], by=('hinge', 0),
                     orient=dome_rot, color='trans neon green')
        put('3020', s*200, -88, -80, r=ry)
        # Sloping transparent front of the pod, hinged from its roof.
        ph = put('4275b', s*200-10, -96, -100, 'white', r=spin(UP,-90))
        pf = m.attach('4276b', to=ph.hinge[0], by=('hinge',0),
                      orient=rx(-45) @ ry, color='black')
        m.attach('2466', to=pf.open[0], by=('hole',0),
                 orient=rx(-45), color='trans neon green')
        # Swept wing surfaces and a second SNOT block carry the rear engines.
        put('3460', s*140, -32, 30)
        rear = put('2434', s*200, -80, 20, r=ry)
        arm = put('4476', s*340, -60, 60, r=rz(s*90))
        bracket = put('3956', s*320, -60, 80,
                      r=rz(-90*s) @ rx(90))
        put('4591', s*320, -60, 88, 'white',
            r=rz(-90*s) @ rx(90))
        put('3298', s*200, -104, 10, r=spin(UP,180))

    # A thin belly and four white engine/landing units brace the long nose.
    put('3029', 0, 0, -180, r=ry)
    put('3020', 0, -8, -60)
    for s in [-1, 1]:
        put('3935' if s == -1 else '3936', s*80, 0, -240)
        put('4229', s*80, 8, -220, 'white', r=spin(UP,180))
        put('4229', s*60, 8, 20, 'white', r=spin(UP,180))
        holder = put('6019', s*70, -32, -230, r=spin(UP,90*s))
        m.attach('2569', to=holder.clip[0], by=('bar',0),
                 orient=rx(90), color='trans neon green')

    # Rear bulkhead and the fifth luminous octagonal window.
    rearframe = put('2443', 0, -72, 50, r=spin(UP,180))
    m.attach('2418a', to=rearframe.hinge[4], by=('hinge',0),
             orient=rx(-90) @ spin(UP,180), color='trans neon green')
    pivot = put('4275b', 10, -80, 40, 'white', r=spin(UP,-90))
    tilted = m.attach('4276b', to=pivot.hinge[0], by=('hinge',0),
                       orient=rx(-45) @ ry, color='black')
    canopy = m.attach('2408p01', to=tilted.open[0], by=('hole',10),
                       orient=rx(-45), color='trans neon green')
    # The radar crown follows the original's dish and lateral white aerials.
    radar_hinge = m.attach('4276b', to=canopy.stud[6], by=('hole',1),
                           orient=rx(-45) @ spin(UP,-90), color='white')
    radar_top = m.attach('4275b', to=radar_hinge.hinge[0], by=('hinge',0),
                         orient=rx(-30) @ ry, color='black')
    riser = m.attach('3022', to=radar_top.open[0], by=('hole',0),
                     orient=rx(-30), color='white')
    dish = m.attach('4285a', to=riser.stud[0], by=('hole',0),
                     orient=rx(-30), color='black')
    for side in [-1, 1]:
        m.attach('4596', to=dish.stud[0 if side == -1 else 3],
                 by=('hole',0), orient=rx(-30) @ spin(UP,90*side), color='white')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
