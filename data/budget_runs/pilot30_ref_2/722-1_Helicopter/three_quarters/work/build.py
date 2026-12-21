"""An 87-piece helicopter made exclusively from the original set's inventory.

The cabin is hollow, with continuous bricks supporting its glazed roof.
The full main rotor, tapered body, long tail boom and both skids are retained.
Both rotors use stud connections; the smaller rotor sits on the tail crown.
"""
from brickagent import Assembly, ID, UP, move, spin

# Part, LDraw color, X/Y/Z in LDU, rotation about UP in degrees.
_BODY = (
    ("3036", 4, 0, 0, 0, 0),
    ("3004", 4, 20, -24, 50, 0),
    ("3004", 47, -40, -24, 50, 0),
    ("3040a", 7, -10, -24, 50, 180),
    ("3040a", 7, 50, -24, 50, 180),
    ("3660b", 4, 70, -24, 40, 90),
    ("3660b", 4, 70, -24, -40, 90),
    ("3660b", 4, -70, -24, 40, -90),
    ("3660b", 4, -70, -24, 0, -90),
    ("3660b", 4, -70, -24, -40, -90),
    ("3040a", 7, -10, -24, -50, 0),
    ("3040a", 7, 50, -24, -50, 0),
    ("3004", 47, -40, -24, -50, 0),
    ("3004", 4, 20, -24, -50, 0),
    ("3004", 47, -90, -48, 40, -90),
    ("3010", 47, -90, -48, -20, -90),
    ("3004", 7, 0, -48, 50, 0),
    ("3004", 7, 0, -48, -50, 0),
    ("3010", 7, 90, -48, 0, -90),
    ("3010p04", 7, 60, -48, -50, 0),
    ("3010p04", 7, 60, -48, 50, 180),
    ("3822", 7, -70, -48, -50, -90),
    ("3821", 7, -70, -48, 50, -90),
    ("3010", 4, 20, -72, 50, 0),
    ("3039", 4, 70, -72, 40, 90),
    ("3039", 4, 70, -72, -40, 90),
    ("3747a", 4, 90, -72, 0, 90),
    ("3010", 4, 20, -72, -50, 0),
    ("3004", 4, 110, -96, 0, -90),
    ("3010", 4, 0, -96, 50, 0),
    ("3010", 4, 0, -96, -50, 0),
    ("3010", 4, 60, -96, 10, 0),
    ("3010", 4, 60, -96, -10, 0),
    ("3008", 4, 200, -96, 10, 0),
    ("3008", 4, 200, -96, -10, 0),
    ("3039", 4, 50, -96, 40, 90),
    ("3039", 4, 50, -96, -40, 90),
    ("3678a", 47, -70, -96, 40, -90),
    ("3678a", 47, -70, -96, 0, -90),
    ("3678a", 47, -70, -96, -40, -90),
    ("3939", 47, -30, -120, 0, -90),
    ("3939", 47, -10, -120, 0, 90),
    ("3023b", 4, 270, -72, 0, -90),
    ("3666", 4, 50, -104, 0, -90),
    ("3020", 4, 180, -104, 0, 0),
    ("3020", 7, 100, -104, 0, 0),
    ("3004", 4, 70, -128, 0, -90),
    ("3298", 4, 90, -128, 0, 90),
    ("3747a", 4, 50, -128, 0, -90),
    ("3020", 4, 300, -72, -40, -90),
    ("3747a", 4, 310, -96, 0, 90),
    ("3004", 4, 290, -96, 0, -90),
    ("3021", 4, 290, -104, 0, 0),
    ("3022", 4, 340, -104, 0, 90),
    ("3004", 4, 350, -128, 0, -90),
    ("3298", 4, 330, -128, 0, -90),
    ("3003", 4, 20, -152, 0, 0),
    ("3298", 4, 50, -152, 0, 90),
    ("3665a", 4, 290, -64, -10, -90),
    ("3665a", 4, 310, -40, -10, -90),
    ("3005", 4, -10, 0, 70, 0),
    ("3005", 4, 50, 0, 70, 0),
    ("3008", 4, 0, 24, 70, 0),
    ("3665a", 4, -90, 24, 70, -90),
    ("3666", 7, -40, 48, 70, 0),
    ("3710", 7, 60, 48, 70, 0),
    ("3005", 4, -10, 0, -70, 0),
    ("3005", 4, 50, 0, -70, 0),
    ("3008", 4, 0, 24, -70, 0),
    ("3665a", 4, -90, 24, -70, -90),
    ("3666", 7, -40, 48, -70, 0),
    ("3710", 7, 60, 48, -70, 0),
)


def main_rotor():
    rotor = Assembly("main_rotor")
    center = rotor.add("3461", color="yellow")
    # Two continuous, overlapping layers keep each long blade connected.
    for side in (-1, 1):
        for stem, col, x, y, z in (
            ("3666", "red", 70, -28, 0),
            ("3460", "red", 210, -28, 0),
            ("3023b", "light grey", 310, -28, 0),
            ("3795", "red", 110, -20, 10),
            ("3020", "red", 210, -20, 10),
            ("3020", "red", 290, -20, 10),
        ):
            rotor.add(stem, color=col, pose=move(side*x, y, side*z))
    return rotor, center.hole[9]


def build():
    model = Assembly("helicopter")
    for stem, col, x, y, z, yaw in _BODY:
        piece = model.add(stem, color=col,
                          pose=move(x, y, z) @ spin(UP, yaw))
        if (x, y, z) == (350, -128, 0):
            tail_crown = piece
        if stem == "3003":
            mast = piece

    hub = model.attach("3024", to=mast.stud.near((30, -152, 10)),
                       by=("hole", 0), orient=ID, color="light grey")
    rotor, socket = main_rotor()
    model.attach(rotor, to=hub.stud[0], by=socket, orient=spin(UP, 30))
    model.attach("3461", to=tail_crown.stud[0], by=("hole", 9),
                 orient=spin(UP, 45), color="yellow")
    return model


if __name__ == "__main__":
    from brickagent import check, view
    model = build()
    check(model)
    model.write("model.mpd")
    view(model, "preview.png")
