from brickagent import Assembly, UP, move, spin


def build():
    portrait = Assembly('stormtrooper_portrait')
    boards = [portrait.add('3029', color='white', pose=move(0, 0, z))
              for z in (-120, -40, 40, 120)]

    def place(stem, color, x, y, z, angle=0):
        return portrait.add(stem, color=color,
                            pose=move(x, y, z) @ spin(UP, angle))

    for x in (-60, 60):
        place('3031', 'red', x, -8, -100)
    for x in (-100, 100):
        place('87079', 'red', x, -8, 80, 90)
    place('30565', 'white', -40, -16, -80, 270)
    place('30565', 'white', 40, -16, -80)
    place('6636', 'black', 0, -8, -30)
    place('2450', 'black', -30, -8, 10, 180)
    place('2450', 'black', 30, -8, 10, 90)
    place('41770', 'white', -40, -16, 0, 270)
    place('41769', 'white', 40, -16, 0, 90)
    place('87079', 'white', 0, -8, 60)
    spacer = place('3795', 'white', 0, 8, -140)

    # The support's studs enter the underside of the upper backing panel.
    hinge = portrait.attach('44301a', to=spacer.hole.near((10, 16, -150)),
                            by=('stud', 0), orient=spin(UP, 90), color='white')
    arm = portrait.attach('30553', to=hinge.hinge[0], by=('hinge', 0),
                          orient=spin((1, 0, 0), -45), color='white')
    portrait.attach('23948', to=arm.cross[0], by=('axle', 0),
                    slide=-107.5, color='light bluish grey')
    model = Assembly('First_Order_stormtrooper')
    model.add(portrait, pose=spin(UP, 180) @ spin((1, 0, 0), -60))
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
