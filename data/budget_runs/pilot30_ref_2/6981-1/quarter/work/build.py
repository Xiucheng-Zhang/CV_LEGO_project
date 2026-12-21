"""A reduced Blacktron Aerial Intruder, retaining its canopy and twin pods."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    m = Assembly('Aerial Intruder - reduced')
    rz = spin(UP, -90)
    def put(part, x, y, z, color='black', rot=ID):
        return m.add(part, pose=move(x, y, z) @ rot, color=color)

    base = put('3036', 0, 0, 0)
    put('3029', 0, -8, -100, rot=rz)
    # Long chassis rails replace the layered side walls.
    for sign in (-1, 1):
        put('2465', sign*50, -24, -100, rot=rz)
        put('3001', sign*60, -48, 20, rot=rz)
        put('3460', sign*140, -8, 10)
        put('3020', sign*200, 0, -20, rot=rz)
        put('3935' if sign < 0 else '3936', sign*80, 0, -240)
        put('2434', sign*200, -56, 0, rot=rz)
        put('3795', sign*200, -8, -100, color='white', rot=rz)
        put('3004', sign*200, -32, -50, color='white')
        pod = put('2434', sign*200, -80, -80, rot=rz)
        # Two hinged octagonal shell halves around each side pod.
        for side in (-1, 1):
            orient = spin((0, 0, 1), 90*side) @ spin(UP, 180)
            h = put('3937', sign*200+side*44, -60, -110, rot=orient)
            dome_rot = spin((0, 0, 1), 90*side)
            m.attach('2418a', to=h.hinge[0], by=('hinge', 0),
                     orient=dome_rot, color='trans neon green')
        put('3023b', sign*200, -64, 10)
        put('3934' if sign < 0 else '3933', sign*140, -72, 40,
            rot=spin(UP, 90*sign))
        # Engines beneath the broad rear wing and the nose.
        put('4229', sign*200, 8, -20, 'white', spin(UP, 180))
        put('4229', sign*60, 8, -240, 'white', spin(UP, 180))

        # Inclined outriggers and white finned engines preserve the full span.
        put('4476', sign*340, -36, 40, rot=spin((0, 0, 1), 90*sign))
        engine_rot = Pose(rot=(0, 0, -sign, -sign, 0, 0, 0, 1, 0))
        put('3956', sign*320, -36, 60, rot=engine_rot)
        put('4591', sign*320, -36, 68, 'white', engine_rot)
        holder = put('4081b', sign*50, -32, -210, rot=spin(UP, 90*sign))
        m.attach('2569', to=holder.open[0 if sign > 0 else 1], by=('tube', 0),
                 orient=spin((1, 0, 0), 90), color='trans neon green')

    # A single hinged mount carries the large original printed canopy.
    hinge = put('4275b', -50, -56, 0, rot=rz)
    tilt = spin((1, 0, 0), -45)
    leaf = m.attach('4276b', to=hinge.hinge[0], by=('hinge', 0),
                    orient=tilt @ spin(UP, 90), color='black')
    canopy = m.attach('2408p01', to=leaf.open[0], by=('hole', 1),
                      orient=tilt, color='trans neon green')
    # Level the dish with a second hinge above the sloping canopy.
    dish_hinge = m.attach('4275b', to=canopy.stud[7], by=('hole', 0),
                          orient=tilt @ rz, color='black')
    turret_tilt = spin((1, 0, 0), -9)
    dish_leaf = m.attach('4276b', to=dish_hinge.hinge[0], by=('hinge', 0),
                         orient=turret_tilt @ spin(UP, 90), color='black')
    turntable = m.attach('2460', to=dish_leaf.open[0], by=('hole', 0),
                         orient=turret_tilt, color='black')
    dish = m.attach('4285a', to=turntable.pin[0], by=('socket', 0), seat='center',
                    orient=turret_tilt, color='black')
    gun_base = m.attach('3709b', to=dish.stud[0], by=('hole', 2),
                        orient=turret_tilt, color='black')
    for sign in (-1, 1):
        m.attach('4596', to=gun_base.stud[0 if sign < 0 else 6],
                 by=('hole', 1 if sign < 0 else 0),
                 orient=turret_tilt @ spin(UP, 90*sign), color='white')
    # Rear octagonal window closes the central fuselage.
    frame = put('2443', 0, -72, 50, rot=spin(UP, 180))
    m.attach('2418a', to=frame.hinge[4], by=('hinge', 0),
             orient=spin((1,0,0), -90) @ spin(UP, 180), color='trans neon green')
    return m


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
