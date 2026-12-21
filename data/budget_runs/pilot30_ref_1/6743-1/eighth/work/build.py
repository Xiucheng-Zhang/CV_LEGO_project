from brickagent import Assembly, ID, UP, move, spin


def build():
    """A 21-piece reduction using only the Street Speeder's original stock."""
    model = Assembly('Street Speeder — 21 pieces')
    # The floor connects all four original wheel-and-pin assemblies.
    base = model.add('3035', color='light bluish grey', pose=spin(UP, 90))
    mounts = {}
    for z in (-60, 60):
        for x in (-30, 30):
            orient = spin(UP, 90 if x > 0 else -90)
            mount = model.attach('2458', to=base.stud.near((x, 0, z-10)),
                                 by=('hole', 0 if x > 0 else 1), orient=orient,
                                 color='light bluish grey')
            mounts[x,z] = mount
            rim = model.attach('55981', to=mount.pin[0], by=('socket', 0),
                               orient=spin(UP, -90 if x > 0 else 90),
                               slide=0, color='light bluish grey')
            model.attach('30648', to=rim.fixed[0], by=('fixed', 0), color='rubber black')
    # Two diagonal supports carry the full-length green side panels.
    rails = []
    for x,z in ((-30,-60),(30,60)):
        model.attach('3004', to=mounts[x,z].stud[0], by=('hole',0),
                     orient=spin(UP, 90 if x>0 else -90), color='green')
        rails.append(model.add('3034', pose=move(x*4/3,-56,0) @ spin(UP,90), color='green'))
    wind = model.attach('58181', to=rails[0].stud.near((-50,-56,-10)),
                        by=('hole',0), orient=ID, color='trans clear')
    roof = model.attach('3032', to=wind.stud[0], by=('hole',0), orient=ID, color='green')
    model.add('3032', pose=move(0,-64,-60), color='light bluish grey')
    model.attach('2431', to=roof.stud.near((-10,-88,30)),
                 by=('hole',0), orient=spin(UP,90), color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
