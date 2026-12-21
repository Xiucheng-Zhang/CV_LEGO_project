"""A 26-piece miniature Bricktober bakery using the original inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def build():
    model = Assembly('Bricktober bakery - 26 pieces')
    base = model.add('3035', color='black', pose=move(20,8,10))
    grass = model.attach('3460', color='green', to=base.stud.near((-50,8,-20)), by=('hole',0), orient=ID)
    # Green masonry forms the shopfront beneath a broad white cornice.
    for x,z in [(-40,20),(80,20),(20,40)]:
        model.add('98283', color='sand green', pose=move(x,-16,z))
    model.add('4216', color='sand blue', pose=move(20,-16,20))
    sign = model.add('11211', color='tan', pose=move(0,-48,20))
    model.add('3034', color='white', pose=move(20,-24,30))
    # Two storeys of sand-blue piers, separated by white floor bands.
    for y in (-48,-80):
        front_piers = (-40,80) if y == -48 else (-40,20,80)
        for x in front_piers:
            model.add('4216', color='sand blue', pose=move(x,y,20))
        for x in (-50,90):
            model.add('4216', color='sand blue', pose=move(x,y,50) @ spin(UP,90))
        if y == -48:
            model.add('3034', color='white', pose=move(20,-56,30))
    model.add('4510', color='white', pose=move(20,-88,20))
    # A single large roof replaces the original's many little roof sections.
    model.add('3035', color='black', pose=move(20,-96,30))
    for x in (-20,60):
        model.add('85984', color='black', pose=move(x,-96,20))
    badge = model.attach('15573', color='dark bluish grey', to=sign.open[0], by=('hole',0), orient=spin((1,0,0),90))
    model.attach('33125', color='dark orange', to=badge.open[0], by=('hole',0), orient=Pose(rot=(0,0,-1,-1,0,0,0,1,0)))
    pole = model.attach('64644', color='tan', to=grass.stud.near((-30,0,-20)), by=('tube',0), orient=ID)
    model.attach('4740', color='dark tan', to=pole.open[0], by=('tube',0), orient=ID)
    return model


if __name__ == '__main__':
    from brickagent import check
    model = build()
    check(model)
    model.write('model.mpd')
