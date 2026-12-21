from brickagent import Assembly, ID, UP, move, spin


def build():
    """Build a 35-piece Spy-Trak using only the original inventory."""
    model = Assembly('Spy Trak compact')
    # Two transverse decks overlap the longitudinal spine.
    model.add('3034', pose=spin(UP,90), color='black')
    for z,col in [(-100,'blue'),(100,'black')]:
        model.add('3032', pose=move(0,-8,z), color=col)
        for side in [-1,1]:
            rot=ID if side==1 else spin(UP,180)
            mount=model.add('2444',pose=move(side*60,0,z) @ rot,color=col)
            pin=model.attach('3673',to=mount.socket[0],by=('pin',0),orient=rot,color='light grey')
            model.attach('2515a',to=pin.pin[1],by=('socket',0),orient=spin(UP,90*side),color='black')
    # A dropped cockpit tray and the full-length transparent canopy.
    model.add('4732',pose=move(0,-16,-200) @ spin(UP,180),color='black')
    model.add('3020',pose=move(0,-16,-100),color='black')
    model.add('3001',pose=move(0,-40,-100),color='blue')
    slope=model.add('3037',pose=move(0,-64,-110) @ spin(UP,180),color='blue')
    hinge=model.attach('4315',to=slope.stud.near((-30,-64,-110)),by=('hole',0),orient=ID,color='black')
    model.attach('2507',to=hinge.hinge[0],by=('hinge',0),orient=ID,color='trans red')
    model.add('3020',pose=move(0,-8,-280) @ spin(UP,90),color='black')
    # Hinged equipment pod, with the printed panels in their intended orientation.
    pod_hinge=model.add('4625',pose=move(0,-16,90),color='blue')
    side=spin((1,0,0),90)
    end=side @ spin(UP,180)
    model.attach('4857',to=pod_hinge.hinge[0],by=('hinge',0),orient=end,color='blue')
    model.add('4854',pose=move(0,-56,188) @ end,color='blue')
    for x,stem,angle in [(-30,'2362ap53',90),(30,'2362ap54',-90)]:
        model.add('3004',pose=move(x,-56,180) @ side @ spin(UP,90),color='blue')
        model.add('3040b',pose=move(x,-46,84) @ end,color='black')
        model.add(stem,pose=move(x,-56,108) @ side @ spin(UP,angle),color='black')
    for x in [-30,30]:
        model.add('3957a',pose=move(x,-86,180) @ end,color='trans red')
    # Matching outward-facing police slopes bridge the visual gap at the waist.
    for x,angle in [(-10,-90),(10,90)]:
        model.add('3298p53',pose=move(x,-24,0) @ spin(UP,angle),color='black')
    return model


if __name__ == '__main__':
    from brickagent import check
    check(build())
