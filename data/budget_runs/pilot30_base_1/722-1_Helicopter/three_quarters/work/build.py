"""87-piece helicopter using only the original model's inventory.

The cabin shell and skids support the hollow fuselage. The main rotor retains
its laminated blades; both yellow rotors have positive stud connections.
"""
from brickagent import Assembly, ID, Pose, check, move

# Quarter-turn orientations about the vertical axis.
QUARTER = Pose((0, 0, 1, 0, 1, 0, -1, 0, 0))
HALF = Pose((-1, 0, 0, 0, 1, 0, 0, 0, -1))
THREE_QUARTER = Pose((0, 0, -1, 0, 1, 0, 1, 0, 0))
ROTOR_ANGLE = Pose((0.866026552831468, 0, -0.499998009786883,
                    0, 1, 0, 0.499998009786883, 0, 0.866026552831468))

# Label, part, colour, position in LDU, orientation.
# These grid placements preserve the outer shell while removing buried filler.
BODY = [
    (0, "3036", 4, (0, 0, 0), ID),
    (2, "3004", 4, (20, -24, 50), ID),
    (5, "3040a", 7, (-10, -24, 50), HALF),
    (6, "3040a", 7, (50, -24, 50), HALF),
    (7, "3660b", 4, (70, -24, 40), THREE_QUARTER),
    (9, "3660b", 4, (70, -24, -40), THREE_QUARTER),
    (10, "3660b", 4, (-70, -24, 40), QUARTER),
    (11, "3660b", 4, (-70, -24, 0), QUARTER),
    (12, "3660b", 4, (-70, -24, -40), QUARTER),
    (15, "3040a", 7, (-10, -24, -50), ID),
    (16, "3040a", 7, (50, -24, -50), ID),
    (18, "3004", 4, (20, -24, -50), ID),
    (23, "3004", 47, (-90, -48, 40), QUARTER),
    (24, "3010", 47, (-90, -48, -20), QUARTER),
    (25, "3004", 7, (0, -48, 50), ID),
    (26, "3004", 7, (0, -48, -50), ID),
    (28, "3010", 7, (90, -48, 0), QUARTER),
    (29, "3010p04", 7, (60, -48, -50), ID),
    (30, "3010p04", 7, (60, -48, 50), HALF),
    (33, "3822", 7, (-70, -48, -50), QUARTER),
    (34, "3821", 7, (-70, -48, 50), QUARTER),
    (37, "3010", 4, (20, -72, 50), ID),
    (38, "3039", 4, (70, -72, 40), THREE_QUARTER),
    (39, "3039", 4, (70, -72, -40), THREE_QUARTER),
    (40, "3747a", 4, (90, -72, 0), THREE_QUARTER),
    (42, "3010", 4, (20, -72, -50), ID),
    (46, "3004", 4, (110, -96, 0), QUARTER),
    (47, "3623", 4, (-30, -96, 50), ID),
    (48, "3623", 4, (-30, -96, -50), ID),
    (49, "3004", 4, (20, -96, 50), ID),
    (50, "3004", 4, (20, -96, -50), ID),
    (51, "3010", 4, (60, -96, 10), ID),
    (52, "3010", 4, (60, -96, -10), ID),
    (53, "3008", 4, (200, -96, 10), ID),
    (54, "3008", 4, (200, -96, -10), ID),
    (55, "3039", 4, (50, -96, 40), THREE_QUARTER),
    (56, "3039", 4, (50, -96, -40), THREE_QUARTER),
    (57, "3678a", 47, (-70, -96, 40), QUARTER),
    (58, "3678a", 47, (-70, -96, 0), QUARTER),
    (59, "3678a", 47, (-70, -96, -40), QUARTER),
    (60, "3939", 47, (-30, -120, 0), QUARTER),
    (61, "3939", 47, (-10, -120, 0), THREE_QUARTER),
    (62, "3023b", 4, (270, -72, 0), QUARTER),
    (63, "3666", 4, (50, -104, 0), QUARTER),
    (66, "3020", 7, (100, -104, 0), ID),
    (67, "3004", 4, (70, -128, 0), QUARTER),
    (68, "3298", 4, (90, -128, 0), THREE_QUARTER),
    (69, "3747a", 4, (50, -128, 0), QUARTER),
    (71, "3020", 4, (300, -72, -40), QUARTER),
    (72, "3747a", 4, (310, -96, 0), THREE_QUARTER),
    (73, "3004", 4, (290, -96, 0), QUARTER),
    (74, "3021", 4, (290, -104, 0), ID),
    (76, "3004", 4, (350, -128, 0), QUARTER),
    (77, "3298", 4, (330, -128, 0), QUARTER),
    (78, "3024", 46, (350, -136, -10), ID),
    (81, "3003", 4, (20, -152, 0), ID),
    (82, "3298", 4, (50, -152, 0), THREE_QUARTER),
    (86, "3005", 4, (-10, 0, 70), ID),
    (87, "3005", 4, (50, 0, 70), ID),
    (88, "3008", 4, (0, 24, 70), ID),
    (89, "3665a", 4, (-90, 24, 70), QUARTER),
    (90, "3666", 7, (-40, 48, 70), ID),
    (91, "3710", 7, (60, 48, 70), ID),
    (92, "3005", 4, (-10, 0, -70), ID),
    (93, "3005", 4, (50, 0, -70), ID),
    (94, "3008", 4, (0, 24, -70), ID),
    (95, "3665a", 4, (-90, 24, -70), QUARTER),
    (96, "3666", 7, (-40, 48, -70), ID),
    (97, "3710", 7, (60, 48, -70), ID),
 ]


def main_rotor():
    rotor = Assembly("main_rotor")
    hub = rotor.add("3461", color="yellow")
    for stud in (2, 5):
        rotor.attach("3024", to=hub.stud[stud], by=("hole", 0),
                     orient=ID, color="light grey")
    for side in (-1, 1):
        # Narrow upper strips bridge the wider lower plates into one blade.
        for stem, x, colour in (("3666", 70, "red"),
                                ("3460", 210, "red"),
                                ("3023b", 310, "light grey")):
            rotor.add(stem, color=colour, pose=move(side*x, -28, 0))
        for stem, x in (("3795", 110), ("3020", 210), ("3020", 290)):
            rotor.add(stem, color="red", pose=move(side*x, -20, side*10))
    return rotor, hub.hole[9]


def build():
    model = Assembly("reduced_helicopter")
    body = {}
    for label, stem, colour, pos, orientation in BODY:
        body[label] = model.add(stem, color=colour,
                                pose=move(*pos) @ orientation)

    # Replace the projecting tail bearing with a compact plate and mount the
    # yellow tail cross horizontally on a stud at the top of the tail fin.
    model.add("3022", color="red", pose=move(340, -104, 0))
    model.attach("3461", to=body[76].stud[0], by=("hole", 9),
                 orient=ID, color="yellow")

    # A single cap replaces the original unsupported main-rotor bearing.
    cap = model.attach("3024", to=body[81].stud[2], by=("hole", 0),
                       orient=ID, color="red")
    rotor, underside = main_rotor()
    model.attach(rotor, to=cap.stud[0], by=underside, orient=ROTOR_ANGLE)
    return model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
