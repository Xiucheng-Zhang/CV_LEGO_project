from brickagent import Assembly, ID, spin


def build():
    model = Assembly('compact_mail_truck')
    chassis = model.add('3034', pose=spin((0, 1, 0), 90), color='black')
    body = model.attach('3002', to=chassis.stud.near((-10, 0, -70)),
                        by=('hole', 1), orient=spin((0, 1, 0), -90), color='red')
    # Four complete wheels on two axles.
    for z in (-60, 80):
        axle = model.attach('4600', to=chassis.hole.near((-10, 8, z-10)),
                            by=('stud', 0), orient=ID, color='light grey')
        for i in (0, 1):
            rim = model.attach('4624', to=axle.hinge[i], by=('hinge', 0), color='light grey')
            # This offset-tread tyre seats concentrically on its matching rim.
            model.add('4084', pose=rim.pose, color='black')
    model.attach('3823', to=body.stud.near((-10, -24, -70)),
                 by=('hole', 2), orient=ID, color='trans clear')
    # The two large plates replace the many small trailer wall bricks.
    for side in (-1, 1):
        holder = model.attach('4070', to=body.stud.near((side*10, -24, -30)),
                              by=('hole', 1), orient=spin((0, 1, 0), -side*90), color='black')
        orientation = spin((0, 1, 0), -side*90) @ spin((1, 0, 0), 90)
        # Select a lower edge hole, leaving the wall above the wheels.
        panel_hole = 0 if side == 1 else 44
        model.attach('3029', to=holder.open[0], by=('hole', panel_hole),
                     orient=orientation, color='white')
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
