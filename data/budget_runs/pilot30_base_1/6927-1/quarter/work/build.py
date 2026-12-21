"""A compact six-wheel planetary survey vehicle, using 41 original pieces."""
from brickagent import Assembly, ID, UP, move, spin
from brickagent.pose import Pose


def build():
    model = Assembly('Planetary survey rover')
    def put(part, color, xyz, orient=ID):
        return model.add(part, color=color, pose=move(*xyz) @ orient)

    # The long Technic rails carry all six original wheels.
    put('3035', 'black', (0, 0, 0))
    for side in (-1, 1):
        rail = put('3895', 'black', (side*70, -24, 80), spin(UP, 90))
        for z in (0, 80, 160):
            pin = put('3749', 'light grey', (side*80, -14, z),
                      ID if side == 1 else spin(UP, 180))
            rim = put('3482', 'light grey', (side*90, -14, z), spin(UP, side*90))
            model.attach('3483', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
        put('3010p04', 'white', (side*70, -48, 120), spin(UP, side*90))
    put('3034', 'white', (0, -56, 120))
    put('3036', 'blue', (0, -64, 120), spin(UP, 90))

    # Tall window pieces replace the many small bricks of the laboratory.
    for side in (-1, 1):
        window = put('4033', 'blue', (side*50, -136, 120), spin(UP, side*90))
        model.attach('3855b', to=window.hinge[0], by=('hinge', 0), color='trans yellow')
    put('4033', 'blue', (0, -136, 70))
    roof = put('3036', 'trans yellow', (0, -144, 120), spin(UP, 90))

    # Broad transparent nose retains the original forward slope.
    nose = put('4228', 'trans dark blue', (0, -48, -30))
    model.attach('3939', to=nose.open[4], by=('hole', 4), orient=ID, color='trans dark blue')

    # Two upright radar supports and dishes, with green feed horns.
    upright = Pose(rot=(0, 1, 0, 1, 0, 0, 0, 0, -1))
    dish_orientation = Pose(rot=(0, 1, 0, 0, 0, -1, -1, 0, 0))
    for z in (70, 170):
        mount = put('4070', 'light grey', (-10, -168, z), spin(UP, -90))
        mast = model.attach('3710', to=mount.open[0], by=('hole', 3), orient=upright, color='light grey')
        dish = model.attach('3960', to=mast.hole[0], by=('stud', 0), orient=dish_orientation, color='light grey')
        model.attach('3062b', to=dish.tube[0], by=('open', 0), orient=dish_orientation, color='trans green')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
