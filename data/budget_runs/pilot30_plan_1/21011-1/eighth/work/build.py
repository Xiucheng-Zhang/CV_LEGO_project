from brickagent import Assembly, ID, UP, at, move, spin


def build():
    model = Assembly('Brandenburg Gate — reduced')
    bases = [model.add('3033', pose=at(x=x), color='dark bluish grey') for x in (-5, 5)]

    def seated(stem, support, x, y, z, color='tan', rotation=ID, kind='hole'):
        # Match an underside connector to an existing stud at the intended pose.
        pose = move(x, y, z) @ rotation
        probe = Assembly('probe').add(stem, pose=pose)
        sources = list(getattr(probe, kind))
        targets = list(support.stud) + list(support.open)
        distance, i, target = min([
            (sum((a-b)**2 for a,b in zip(source.at,target.at)), i, target)
            for i,source in enumerate(sources) for target in targets
        ], key=lambda pair: pair[0])
        if distance > 0.001:
            raise ValueError(f'{stem}: no seated connector at {(x,y,z)}; distance={distance}')
        return model.attach(stem, to=target, by=(kind,i), orient=rotation, color=color)

    # Six deep piers with a wider central passage.
    piers = []
    for x in (-110, -70, -30, 30, 70, 110):
        base = bases[0 if x < 0 else 1]
        lower = seated('3245a', base, x, -48, 0, rotation=spin(UP,90))
        piers.append(seated('3245a', lower, x, -96, 0, rotation=spin(UP,90)))

    cornices=[]
    for x, pier in ((-60,piers[0]),(60,piers[3])):
        for z in (-20,20):
            cornices.append(seated('3795',pier,x,-104,z))
    attics = [seated('3001',cornices[2*i],x,-128,0) for i,x in enumerate((-40,40))]
    for x in (-70,-50,50,70):
        seated('3069b',attics[0 if x<0 else 1],x,-136,0,'sand green',spin(UP,90))

    # Each wing has two open column screens and a continuous green roof.
    for side,x in enumerate((-160,160)):
        screens=[seated('30055',bases[side],x,-48,z) for z in (-10,10)]
        roof=seated('3020',screens[0],x,-56,0)
        for dx in (-30,-10,10,30):
            seated('3069b',roof,x+dx,-64,0,'sand green',spin(UP,90))

    sculpture=seated('3020',attics[0],0,-136,0,'light bluish grey')
    for x in (-30,-10,10,30):
        seated('4599a',sculpture,x,-160,-10,'light bluish grey',spin(UP,180),'tube')
    driver=seated('4733',sculpture,10,-160,10,'light bluish grey')
    model.attach('6141',to=driver.open[0],by=('tube',0),orient=ID,color='light bluish grey')
    seated('4162p07',bases[0],0,-8,-50,'black')
    return model


if __name__ == '__main__':
    from brickagent import check
    model=build()
    check(model)
    model.write('model.mpd')
