from brickagent import Assembly, ID, UP, Pose, move, spin, check


def police_pod():
    pod = Assembly("police_pod")
    # Sideways construction keeps the printed panels and red roof bars.
    data = [
        ('4854', 1, (0.0, 0.0, 60.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3068b', 0, (0.0, 0.0, 68.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('4590', 0, (-30.0, 0.0, 84.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('4590', 0, (30.0, 0.0, 84.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3004', 1, (-30.0, 0.0, 52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3004', 1, (30.0, 0.0, 52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3024', 0, (-30.0, 30.0, 52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3024', 0, (30.0, 30.0, 52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('4623', 0, (0.0, 30.0, 52.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('2431', 0, (0.0, -30.0, 52.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('4033', 1, (0.0, 30.0, -20.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('3855b', 36, (0.0, 33.5, 14.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('2362ap53', 0, (-30.0, 0.0, -20.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('2362ap54', 0, (30.0, 0.0, -20.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3623', 0, (-30.0, 10.0, -28.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3623', 0, (30.0, 10.0, -28.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('4623', 0, (0.0, 30.0, -28.0), (1, 0, 0, 0, 0, -1, 0, 1, 0)),
        ('3069b', 1, (-30.0, 0.0, -36.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('3069b', 1, (30.0, 0.0, -36.0), (0, 0, 1, 1, 0, 0, 0, 1, 0)),
        ('4625', 1, (0.0, 30.0, -36.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('4857', 1, (0.0, 0.0, -60.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3068b', 0, (0.0, 0.0, -68.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3023b', 1, (30.0, 0.0, -52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (30.0, 0.0, -44.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (-30.0, 0.0, -52.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('3023b', 1, (-30.0, 0.0, -44.0), (0, 0, -1, -1, 0, 0, 0, 1, 0)),
        ('4873', 0, (0.0, -30.0, -36.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('6141', 36, (-50.0, -30.0, -12.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('6141', 36, (50.0, -30.0, -12.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (30.0, -30.0, 44.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (10.0, -30.0, 44.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (-10.0, -30.0, 44.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
        ('3957a', 36, (-30.0, -30.0, 44.0), (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    ]
    for index, (stem, color, position, rotation) in enumerate(data):
        piece = pod.add(stem, color=color, pose=Pose(rot=rotation, t=position))
        if index == 16:
            handle = piece.bar[0]
    return pod, handle


def build():
    """Return one connected, 70-piece redesign using only the original inventory."""
    model = Assembly("Spy-Trak compact")

    def add(stem, color, x, y, z, rot=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rot)

    # Replace the articulated suspension with two fixed wheel crossmembers.
    for z, color in [(-100, "black"), (100, "blue")]:
        for side in [-1, 1]:
            rotation = ID if side == 1 else spin(UP, 180)
            mount = add("2444", color, side * 60, 0, z, rotation)
            pin = model.attach(
                "3673", to=mount.socket[0], by=("pin", 0),
                orient=rotation, color="light grey",
            )
            model.attach(
                "2515a", to=pin.pin[1], by=("socket", 0),
                orient=spin(UP, 90 * side), color="black",
            )
        add("3666", "black", 0, -8, z - 10)
        add("3700", "black", 0, -32, z - 10)

    # Stud-aligned platforms and a continuous longitudinal spine.
    add("3032", "black", 0, -40, -100, spin(UP, 90))
    add("3031", "black", 0, -40, 100)
    add("3034", "black", 0, -48, 0, spin(UP, 90))
    add("3700", "black", 0, -72, -10)
    add("3700", "black", 0, -72, 10)
    add("3032", "blue", 0, -80, 0)

    # Preserve the long red cockpit, blue bulkhead, and tapered nose.
    add("3020", "black", 0, -48, -100)
    add("3001", "blue", 0, -72, -100)
    add("3037", "blue", 0, -96, -110, spin(UP, 180))
    roof = add("4315", "black", 0, -104, -110)
    model.attach(
        "2507", to=roof.hinge[0], by=("hinge", 0),
        orient=ID, color="trans red",
    )
    add("4732", "black", 0, -32, -200, spin(UP, 180))
    add("3020", "black", 0, -40, -280, spin(UP, 90))
    add("4859", "black", 0, -48, -300)

    # Raised police-marked shoulders and the original radio antenna.
    add("3298p53", "black", -10, -104, 0, spin(UP, -90))
    add("3298p53", "black", 10, -104, 0, spin(UP, 90))
    cap = add("3020", "blue", 0, -112, 0)
    holder = model.attach(
        "4085b", to=cap.stud[0], by=("hole", 0),
        orient=spin(UP, -90), color="blue",
    )
    model.attach(
        "3962a", to=holder.clip[0], by=("bar", 0),
        orient=ID, color="black",
    )

    # Capture the pod's front handle, leaving clearance under its frame.
    spacer = add("3024", "blue", -30, -48, 90)
    clip = model.attach(
        "4081b", to=spacer.stud[0], by=("hole", 0),
        orient=spin(UP, 90), color="blue",
    )
    pod, handle = police_pod()
    model.attach(pod, to=clip.clip[0], by=handle, orient=ID, slide=-8)
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
