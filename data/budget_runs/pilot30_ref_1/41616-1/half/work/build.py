"""A reduced-piece Hermione: hollow head, broad hair panels, original face."""
from brickagent import Assembly, ID, Pose


def build():
    model = Assembly('Hermione simplified')
    def put(part, color, xyz, rot=None):
        return model.add(part, color=color, pose=Pose(t=xyz, rot=rot or ID.rot))

    # Axes for panels facing the front, rear, and sides.
    front = (1,0,0, 0,0,-1, 0,1,0)
    front_inv = (-1,0,0, 0,0,1, 0,1,0)
    back = (1,0,0, 0,0,1, 0,-1,0)
    left = (0,1,0, -1,0,0, 0,0,1)
    quarter = (0,0,1, 0,1,0, -1,0,0)
    half = (-1,0,0, 0,1,0, 0,0,-1)

    # Plinth and two small feet; retain the contrasting sock and shoe bands.
    put('3958', 0, (0,-8,0))
    for x in (-30,30):
        for y,c in [(-16,0),(-24,71),(-32,19)]:
            put('3023b',c,(x,y,0),quarter)
    put('3001',72,(0,-56,0))
    put('3010pzl',72,(0,-56,-30))
    put('3010pzl',72,(0,-56,30),half)
    put('3010',71,(0,-80,30))
    put('11211',71,(-30,-80,0),quarter)
    put('11211',71,(30,-80,0),(0,0,-1,0,1,0,1,0,0))
    put('3004pz3',71,(0,-80,-30))
    for x in (-30,30):
        put('3005',71,(x,-80,-30))
    put('3031',71,(0,-88,0))

    # Sleeves and hands, with the wand and the printed spellbook page.
    for x,r in [(-48,left),(48,(0,-1,0,-1,0,0,0,0,-1))]:
        put('3022',71,(x,-60,0),r)
    put('11476',19,(-56,-50,0),(0,1,0,0,0,-1,-1,0,0))
    hand = put('11476',19,(56,-50,0),(0,-1,0,0,0,-1,1,0,0))
    put('30374',308,(-54,-30,15),(1,0,0,0,0,1,0,-1,0))
    model.attach('3069bph2', color=19, to=hand.stud[0], by=('hole',0),
                 orient=Pose(rot=(0,-1,0,0,0,-1,1,0,0)))

    # An eight-brick hollow head replaces the dense original head core.
    for y in (-128,-168):
        put('22885',71,(0,y,-30))
        put('22885',71,(0,y,30),half)
        put('22885',71,(-30,y,0),quarter)
        put('22885',71,(30,y,0),(0,0,-1,0,1,0,1,0,0))
    put('3020',70,(0,-176,0),quarter)
    for x in (-20,20):
        for z in (-20,20):
            put('15068',70,(x,-168,z),quarter if x<0 else (0,0,-1,0,1,0,1,0,0))

    # The original six-piece face preserves Hermione's characteristic eyes.
    put('3020',19,(0,-108,-48),front_inv)
    put('3710',19,(0,-138,-56),front)
    put('92593',19,(0,-118,-56),front)
    put('2431',19,(0,-98,-56),front)
    for x in (-30,30):
        put('98138pz1',0,(x,-118,-64),front)
    for x in (-20,20):
        put('3023b',70,(x,-158,-48),front_inv)
    for x in (-10,10):
        put('25269',70,(x,-138,-64),front)
    for x in (-30,30):
        put('11477',70,(x,-148,-48),front_inv)

    # Broad side panels and four large curved locks replace many small layers.
    for x,r in [(-48,(0,1,0,0,0,1,1,0,0)),(48,(0,-1,0,0,0,1,-1,0,0))]:
        put('3020',70,(x,-108,0),r)
        put('3710',70,(x,-138,0),r)
    for x,r in [(-40,(0,1,0,0,0,1,1,0,0)),(40,(0,-1,0,0,0,1,-1,0,0))]:
        for z in (-20,20):
            put('15068',70,(x,-148,z),r)

    # Rear hair is bridged across the sparse central supports.
    put('3710',70,(0,-158,48),back)
    for x in (-30,-10,10,30):
        put('11477',70,(x,-148,48),back)
    # Two corner plates and a central filler make a complete lower rear panel.
    put('2420',70,(-30,-98,48),(0,0,1,-1,0,0,0,-1,0))
    put('2420',70,(30,-98,48),(-1,0,0,0,0,-1,0,-1,0))
    put('3023b',70,(0,-118,48),back)
    return model


if __name__ == '__main__':
    from brickagent import check, view
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=30, el=25)
