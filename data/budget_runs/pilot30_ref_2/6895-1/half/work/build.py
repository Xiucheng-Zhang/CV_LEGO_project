"""A compact, rigid-chassis version of the Spy-Trak space police rover."""
from brickagent import Assembly, ID, UP, move, spin, Pose


def build():
    model = Assembly("Spy-Trak reduced")
    def add(part, xyz, color="black", rotation=ID):
        return model.add(part, pose=move(*xyz) @ rotation, color=color)

    # Two axle decks joined by one long central spine.
    add("3034", (0,-8,0), rotation=spin(UP,90))
    add("3032", (0,-16,-100))
    add("3032", (0,-16,100), "blue", spin(UP,90))
    for z in (-120,120):
        for side in (-1,1):
            if z < 0:
                add("3021", (side*50,-8,z))
            else:
                add("3020", (side*60,-8,z))
            rot = ID if side == 1 else spin(UP,180)
            mount = add("2444", (side*80,0,z), "black" if z<0 else "blue", rot)
            pin = model.attach("3673", to=mount.socket[0], by=("pin",0), orient=rot, color="light grey")
            model.attach("2515a", to=pin.pin[1], by=("socket",0), orient=spin(UP,side*90), color="black")

    # Long dropped cockpit, full-size transparent red canopy and pointed nose.
    cockpit = add("4732", (0,-24,-200), rotation=spin(UP,180))
    for point in ((-10,0,-190), (10,0,-190)):
        model.attach("73587p01", to=cockpit.stud.near(point),
                     by=("tube",0), orient=ID, color="black")
    add("3020", (0,-32,-260), rotation=spin(UP,90))
    add("4859", (0,-40,-280))
    for side in (-1,1):
        add("3039", (side*20,-40,-90), rotation=spin(UP,180))
    add("3001", (0,-64,-80), "blue")
    add("3037", (0,-88,-90), "blue", spin(UP,180))
    roof = add("4315", (0,-96,-90))
    model.attach("2507", to=roof.hinge[0], by=("hinge",0), orient=ID, color="trans red")

    # Raised equipment console with outward-facing police insignia.
    for side in (-1, 1):
        add("3700", (side*10,-32,0), rotation=spin(UP,90))
        rot = spin(UP,side*90)
        add("3660b", (side*10,-56,0), rotation=rot)
        add("3298p53", (side*10,-80,0), rotation=rot)
    add("3020", (0,-88,0), "blue")
    radio_clip = add("4085b", (30,-96,10), "blue", spin(UP,180))
    model.attach("3962a", to=radio_clip.clip[0], by=("bar",0),
                 orient=spin(UP,180), color="black")

    # A clip on a jumper fastens the prison pod to the rear deck.
    add("3794a", (0,-24,130))
    clip = add("4085b", (0,-32,130), "blue")
    pod = Assembly("police pod")
    def pod_add(part, color, xyz, rot):
        return pod.add(part, color=color, pose=Pose(tuple(rot), tuple(xyz)))
    pod_add('4854', 1, [0.0, -96.0, 186.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('4590', 0, [-30.0, -96.0, 210.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    pod_add('4590', 0, [30.0, -96.0, 210.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('3004', 1, [-30.0, -96.0, 178.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('3004', 1, [30.0, -96.0, 178.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('4623', 0, [0.0, -66.0, 178.0], [1, 0, 0, 0, 0, -1, 0, 1, 0])
    pod_add('2431', 0, [0.0, -126.0, 178.0], [1, 0, 0, 0, 0, -1, 0, 1, 0])
    pod_add('4033', 1, [0.0, -66.0, 106.0], [1, 0, 0, 0, 0, -1, 0, 1, 0])
    pod_add('3855b', 36, [0.0, -62.5, 140.0], [1, 0, 0, 0, 0, -1, 0, 1, 0])
    pod_add('2362ap53', 0, [-30.0, -96.0, 106.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('2362ap54', 0, [30.0, -96.0, 106.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    pod_add('3623', 0, [-30.0, -86.0, 98.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    pod_add('3623', 0, [30.0, -86.0, 98.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    anchor = pod_add('4623', 0, [0.0, -66.0, 98.0], [1, 0, 0, 0, 0, -1, 0, 1, 0])
    pod_add('3069b', 1, [-30.0, -96.0, 90.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    pod_add('3069b', 1, [30.0, -96.0, 90.0], [0, 0, 1, 1, 0, 0, 0, 1, 0])
    pod_add('4625', 1, [0.0, -66.0, 90.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('4857', 1, [0.0, -96.0, 66.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('3023b', 1, [30.0, -96.0, 74.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('3023b', 1, [30.0, -96.0, 82.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('3023b', 1, [-30.0, -96.0, 74.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('3023b', 1, [-30.0, -96.0, 82.0], [0, 0, -1, -1, 0, 0, 0, 1, 0])
    pod_add('4873', 0, [0.0, -126.0, 90.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('6141', 36, [-50.0, -126.0, 114.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('6141', 36, [50.0, -126.0, 114.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('3957a', 36, [30.0, -126.0, 170.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('3957a', 36, [10.0, -126.0, 170.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('3957a', 36, [-10.0, -126.0, 170.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    pod_add('3957a', 36, [-30.0, -126.0, 170.0], [-1, 0, 0, 0, 0, 1, 0, 1, 0])
    model.attach(pod, to=clip.clip[0], by=anchor.bar[1], orient=ID)
    return model


if __name__ == "__main__":
    from brickagent import check
    check(build())
