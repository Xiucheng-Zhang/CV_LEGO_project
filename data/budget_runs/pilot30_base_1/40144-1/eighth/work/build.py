from brickagent import Assembly, ID, move, spin, check


def build():
    model = Assembly('Small Toys R Us store')
    base = model.add('3030', color='black')

    # Six-stud-wide white ground floor, set behind the entrance.
    for x in (-50, 50):
        model.add('32000', pose=move(x, -24, 20) @ spin((0,1,0),90), color='white')
    model.add('3010', pose=move(0,-24,30), color='white')
    for x in (-30,30):
        model.add('3005', pose=move(x,-24,-10), color='yellow')

    # Blue front facade and upper cornice surround the white walls.
    fronts=[]
    for y in (-48,-72):
        fronts.append(model.add('30414', pose=move(0,y,-10), color='blue'))
        if y == -48:
            for z in (10,30):
                model.add('3010', pose=move(0,y,z), color='white')
        else:
            model.add('3001', pose=move(0,y,20), color='blue')

    # Smooth blue roof, with a small rear overhang.
    for z in (0,40):
        model.add('87079', pose=move(0,-80,z), color='blue')

    model.attach('2431', to=fronts[0].open[0], by=('hole',0), orient=spin((1,0,0),90), color='yellow')
    model.attach('3069b', to=fronts[1].open[1], by=('hole',0), orient=spin((1,0,0),90), color='red')
    for x in (-70,70):
        model.attach('59900', to=base.stud.near((x,0,-10)), by=('tube',0), orient=ID, color='green')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
