"""Reduced Space Police rover, built only from the supplied inventory."""
from brickagent import Assembly, ID, UP, Pose, move, spin


def rear_pod():
    """Horizontal police panels and blue tapered ends around a red window."""
    pod = Assembly("police_pod")
    fittings = []
    # Positions are exact local LDraw geometry; the pod's longitudinal axis is Z.
    for stem, color, xyz, matrix in POD_PARTS:
        fittings.append(pod.add(stem, color=color, pose=Pose(matrix, xyz)))
    # The front lower handle clips the entire pod to the chassis.
    return pod, fittings[16].bar[1]


POD_PARTS = [
    ('4854', 1, (0.0, 0.0, 48.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3068b', 0, (0.0, -0.0, 56.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('4590', 0, (-30.0, -0.0, 72.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('4590', 0, (30.0, -0.0, 72.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3004', 1, (-30.0, 0.0, 40.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3004', 1, (30.0, 0.0, 40.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3024', 0, (-30.0, 30.0, 40.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3024', 0, (30.0, 30.0, 40.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('4623', 0, (0.0, 30.0, 40.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('2431', 0, (0.0, -30.0, 40.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('4033', 1, (0.0, 30.0, -32.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('3855b', 36, (0.0, 33.5, 2.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('2362ap53', 0, (-30.0, 0.0, -32.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('2362ap54', 0, (30.0, 0.0, -32.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('3623', 0, (-30.0, 10.0, -40.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('3623', 0, (30.0, 10.0, -40.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('4623', 0, (0.0, 30.0, -40.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
    ('3069b', 1, (-30.0, 0.0, -48.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('3069b', 1, (30.0, 0.0, -48.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
    ('4625', 1, (0.0, 30.0, -48.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('4857', 1, (0.0, 0.0, -72.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3068b', 0, (0.0, 0.0, -80.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3023b', 1, (30.0, 0.0, -64.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3023b', 1, (30.0, 0.0, -56.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3023b', 1, (-30.0, 0.0, -64.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('3023b', 1, (-30.0, 0.0, -56.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
    ('4873', 0, (0.0, -30.0, -48.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('6141', 36, (-50.0, -30.0, -24.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('6141', 36, (50.0, -30.0, -24.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (30.0, -30.0, 32.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (10.0, -30.0, 32.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (-10.0, -30.0, 32.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ('3957a', 36, (-30.0, -30.0, 32.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
 ]


def build():
    model = Assembly("reduced_space_police_rover")

    def put(stem, xyz, color="black", turn=0):
        return model.add(stem, color=color, pose=move(*xyz) @ spin(UP, turn))

    # A rigid deck replaces the original steering/turntable framework.
    put("3032", (0, 0, 0), "blue")
    for x in (-30, 30):
        for z in (-80, 80):
            put("3666", (x, -8, z), turn=90)
    front = put("2419", (0, -16, -110), "blue", 180)
    rear = put("3795", (0, -16, 120))
    for z, color in ((-120, "black"), (120, "blue")):
        for side in (-1, 1):
            mount = put("2444", (side*60, -8, z), color, 180 if side < 0 else 0)
            pin = model.attach("3673", to=mount.socket[0], by=("pin", 0), color="light grey", orient=spin(UP, 180 if side < 0 else 0))
            model.attach("2515a", to=pin.pin[1], by=("socket", 0), color="black", orient=spin(UP, -90 if side < 0 else 90))

    # Full wedge cockpit on simple fixed supports.
    cockpit_parts = [
        ('3023b', 0, (0.0, -24.0, -130.0), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ('3039', 0, (30.0, -40.0, -120.0), (0, 0, -1, 0, 1, 0, 1, 0, 0)),
        ('3039', 0, (-30.0, -40.0, -120.0), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
        ('4732', 0, (0.0, -32.0, -200.0), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ('3023b', 0, (0.0, -40.0, -130.0), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ('3020', 0, (0.0, -40.0, -280.0), (0, 0, -1, 0, 1, 0, 1, 0, 0)),
        ('3021', 0, (-20.0, -48.0, -110.0), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
        ('3021', 0, (20.0, -48.0, -110.0), (0, 0, 1, 0, 1, 0, -1, 0, 0)),
        ('3001', 1, (0.0, -72.0, -100.0), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ('3037', 1, (0.0, -96.0, -110.0), (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ('4315', 0, (0.0, -104.0, -110.0), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ('4859', 0, (0.0, -48.0, -300.0), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ('2507', 36, (0.0, -100.0, -124.0), (1, 0, 0, 0, 1, 0, 0, 0, 1)),
    ]
    cockpit = []
    for stem, color, xyz, matrix in cockpit_parts:
        cockpit.append(model.add(stem, color=color, pose=Pose(matrix, xyz)))
    for stud in (11, 14):
        model.attach("73587p01", to=cockpit[3].stud[stud], by=("tube", 0), orient=ID, color="black")

    # Central raised console, symmetrical printed side slopes and thrusters.
    put("3032", (0, -16, 0))
    for x in (-30, 30):
        put("3040b", (x, -40, -10), turn=-90 if x < 0 else 90)
    put("3034", (0, -48, 0))
    for x in (-10, 10):
        put("3298p53", (x, -72, 0), turn=-90 if x < 0 else 90)
    put("3020", (0, -80, 0), "blue")
    for x in (-90, 90):
        put("3963", (x, -56, 10), turn=-90 if x < 0 else 90)
    radio_clip = put("4085b", (30, -88, -10), "blue", 90)
    model.attach("3962a", to=radio_clip.clip[0], by=("bar", 0), color="black", orient=spin(UP, 180))

    # Paired red warning lamps remain visible beside the central police console.
    put("3023b", (0, -88, 10), "blue")
    for side in (-1, 1):
        lamp_clip = put("4081b", (side*10, -96, 10), "blue", side*90)
        model.attach("6141", to=lamp_clip.open[1 if side > 0 else 0], by=("tube", 0), color="trans red")

    # The pod is positively retained by its lower handle, rather than resting loose.
    jumper = model.attach("3794a", to=rear.stud.near((-10, -16, 110)), by=("hole", 0), orient=ID, color="black")
    holder = model.attach("4085b", to=jumper.open[0], by=("hole", 0), orient=ID, color="blue")
    pod, handle = rear_pod()
    model.attach(pod, to=holder.clip[0], by=handle, orient=ID)
    return model


if __name__ == "__main__":
    from brickagent import check
    rover = build()
    check(rover)
    rover.write("model.mpd")
