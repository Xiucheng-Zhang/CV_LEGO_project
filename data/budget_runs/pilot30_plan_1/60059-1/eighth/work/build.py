from brickagent import Assembly, ID, UP, spin


def build():
    model = Assembly('compact_logging_truck')
    chassis = model.add('3832', color='dark bluish grey', pose=spin(UP, 90))
    # Wheel mounts bridge the spine and carry full rim/tyre assemblies.
    for z in (-20, 60):
        for side in (-1, 1):
            orient = ID if side == 1 else spin(UP, 180)
            mount = model.attach('4488', to=chassis.stud.near((side*10, 0, z-10*side)),
                                 by=('hole', 0), orient=orient, color='black')
            rim = model.attach('6014a', to=mount.hinge[0], by=('hinge', 0), color='light bluish grey')
            model.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    # Retain the original wide green front, glazing, and curved roof.
    cab = model.attach('87609', to=chassis.stud.near((-10, 0, -90)), by=('hole', 4), orient=ID, color='green')
    glass = model.attach('4176', to=cab.stud[1], by=('hole', 3), orient=ID, color='trans clear')
    model.attach('52031', to=glass.open[0], by=('hole', 13), orient=spin(UP, 180), color='green')
    # The final wheel mount is the rear right support for the pedestal.
    pedestal = model.attach('3941', to=mount.stud.near((10, -8, 70)), by=('hole', 2), orient=ID, color='yellow')
    bracket = model.attach('93274', to=pedestal.stud[3], by=('hole', 0), orient=spin(UP, 180), color='yellow')
    boom_orientation = spin((0, 1, 0), 90) @ spin((0, 0, 1), -90)
    lower = model.attach('30387', to=bracket.open[2], by=('hole', 0), orient=boom_orientation, color='yellow')
    upper = model.attach('30387', to=lower.hinge[0], by=('hinge', 1), yaw=-90, color='yellow')
    # Mount the grapple beneath the upper boom, with its fingers hanging down.
    handle = model.attach('48336', to=upper.hole[3], by=('stud', 0), orient=spin(UP, 90), color='black')
    for slide in (-10, 10):
        model.attach('92220', to=handle.bar[0], by=('clip', 0), slide=slide, orient=spin(UP, 90) @ spin((1, 0, 0), 60), color='yellow')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
