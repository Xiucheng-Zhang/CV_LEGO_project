from brickagent import Assembly, ID, UP, Pose, move, spin, check, parts, connections

# The rear equipment pod keeps its printed panels and four red roof bars.
POD_PARTS = [
    ('4854', 1, (0.0, -0.0, 68.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3004', 1, (-30.0, -0.0, 60.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3004', 1, (30.0, -0.0, 60.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('4623', 0, (0.0, 30.0, 60.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('4033', 1, (0.0, 30.0, -12.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('3855b', 36, (0.0, 33.5, 22.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('2362ap53', 0, (-30.0, -0.0, -12.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('2362ap54', 0, (30.0, -0.0, -12.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('3623', 0, (-30.0, 10.0, -20.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('3623', 0, (30.0, 10.0, -20.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('4623', 0, (0.0, 30.0, -20.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('4625', 1, (0.0, 30.0, -28.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('4857', 1, (0.0, -0.0, -52.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (30.0, -30.0, 52.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (10.0, -30.0, 52.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (-10.0, -30.0, 52.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (-30.0, -30.0, 52.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
]


def build():
    model = Assembly("Spy-Trak reduced")

    def put(stem, color, x, y, z, rotation=ID):
        return model.add(stem, color=color, pose=move(x,y,z) @ rotation)

    # Fixed wheel supports replace the articulated steering framework.
    for z, c in ((-100, "black"), (100, "blue")):
        for side in (-1, 1):
            orient = ID if side == 1 else spin(UP,180)
            mount = put("2444", c, side*80, 0, z, orient)
            pin = model.attach("3673", to=mount.socket[0], by=("pin",0), orient=orient, color="light grey")
            model.attach("2515a", to=pin.pin[1], by=("socket",0), orient=spin(UP, 90*side), color="black")
            if z == 100 and side == 1:
                put("3021", "black", 70, -8, z)
            else:
                put("3020", "black", side*60, -8, z)
        put("3032", c, 0, -16, z)
    put("3034", "black", 0, -24, 0, spin(UP,90))

    # Rear pod support and two bar clips.
    for z in (100,140):
        put("3022", "black", -20,-24,z)
    put("3795", "black", -20,-32,120,spin(UP,90))
    for z in (90,170):
        put("3024", "blue", -30,-40,z)
        put("4081b", "blue", -30,-48,z,spin(UP,90))
    for stem, c, p, r in POD_PARTS:
        put(stem,c,p[0]-10,p[1]-98,p[2]+126+(8 if stem == "3957a" else 0),Pose(r))
    # Raised cockpit with the original full-length red canopy.
    for side in (-1, 1):
        orient = spin(UP,90*side)
        put("3700", "black", side*30,-40,-100,orient)
        put("3039", "black", side*30,-64,-100,orient)
        put("3021", "black", side*20,-72,-90,spin(UP,90))
    put("3001", "blue", 0,-96,-80)
    put("3037", "blue", 0,-120,-90,spin(UP,180))
    hinge = put("4315", "black", 0,-128,-90)
    model.attach("2507", to=hinge.hinge[0], by=("hinge",0), orient=ID, color="trans red")
    put("3700", "black", 0,-40,-110)
    put("3023b", "black", 0,-48,-110)
    put("4732", "black", 0,-56,-180,spin(UP,180))
    put("3021", "black", 0,-64,-270,spin(UP,90))
    put("4859", "black", 0,-72,-280)

    # Compact central equipment platform, retaining both police slopes.
    put("3700", "black", 0,-48,-10)
    for side in (-1,1):
        orient = spin(UP,90*side)
        put("3660b", "black", side*10,-72,0,orient)
        put("3298p53", "black", side*10,-96,0,orient)
    cap = put("3020", "blue", 0,-104,0)
    # Side lamps and the radio restore the small upper silhouette details.
    for x in (-30,30):
        model.attach("6141", to=cap.stud.near((x,-104,10)), by=("tube",0), orient=ID, color="trans red")
    clip = model.attach("4085b", to=cap.stud.near((30,-104,-10)), by=("hole",0), orient=ID, color="blue")
    model.attach("3962a", to=clip.clip[0], by=("bar",0), orient=spin(UP,180), color="black")
    # Original paired rear exhaust / protection bars.
    put("4590", "black", -40,-98,218,Pose((0,0,1,1,0,0,0,1,0)))
    put("4590", "black", 20,-98,218,Pose((0,0,-1,-1,0,0,0,1,0)))
    return model


if __name__ == "__main__":
    model = build()
    print("pieces", len(parts(model)))
    print("components", connections(model).components)
    check(model)
    model.write("model.mpd")
