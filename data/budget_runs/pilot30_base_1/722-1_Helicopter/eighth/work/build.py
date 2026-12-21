"""A compact red helicopter, reduced to fifteen original-stock pieces."""
from brickagent import Assembly, UP, move, spin


def build():
    model = Assembly("compact_helicopter")
    crosswise = spin((0, 1, 0), 90)
    rearward = spin((0, 1, 0), -90)

    # A four-stud-wide floor, carried by two transverse struts and twin skids.
    floor = model.add("3795", pose=move(0, 0, -20), color="red")
    model.add("3795", pose=move(0, 0, 20), color="red")
    for x in (-30, 30):
        model.attach("3010", to=floor.hole.near((x, 8, -30)),
                     by=("stud", 3), orient=crosswise, color="red")
    for z in (-30, 30):
        model.add("3666", pose=move(0, 32, z), color="light grey")

    # Two tall transparent slopes make a broad, faceted windscreen.
    for z in (-20, 20):
        model.add("3678a", pose=move(-30, -48, z) @ crosswise,
                  color="trans clear")
    model.add("3001", pose=move(0, -24, 0) @ crosswise, color="red")
    model.add("3008", pose=move(100, -24, 10), color="red")
    cowling = model.add("3298", pose=move(-10, -48, 0) @ rearward, color="red")
    model.add("3298", pose=move(170, -48, 0) @ crosswise, color="red")

    # The yellow hub carries a long, slightly diagonal two-bladed rotor.
    rotor_pose = spin(UP, 30)
    hub = model.attach("3461", to=cowling.stud[0], by=("hole", 9),
                       orient=rotor_pose, color="yellow")
    model.attach("3460", to=hub.stud[1], by=("hole", 7),
                 orient=rotor_pose, color="red")
    model.attach("3460", to=hub.stud[6], by=("hole", 0),
                 orient=rotor_pose, color="red")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
