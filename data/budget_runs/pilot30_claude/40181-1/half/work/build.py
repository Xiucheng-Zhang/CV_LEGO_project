"""Bricktober Pizza Place, reduced to 54 pieces.

Same footprint and silhouette as the original: black 6x8 base, gray patio,
tri-colour awning on black posts, white curved door awning, two-storey
nougat brick shop with gray floor bands, pizza sign under a white curved
parapet, gray roof with white chimneys and a red patio umbrella.
"""
from brickagent import Assembly, Pose

# LDraw rotation matrices (row-major), as used by the original model.
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
RZ = (0, 0, 1, 0, 1, 0, -1, 0, 0)    # long axis -> Z
RZ2 = (0, 0, -1, 0, 1, 0, 1, 0, 0)   # long axis -> Z (opposite)


def P(x, y, z, rot=I):
    return Pose(rot=tuple(float(v) for v in rot), t=(float(x), float(y), float(z)))


LBG = "light bluish grey"
NOUGAT = "medium nougat"


def build():
    m = Assembly("pizza_place")
    add = lambda part, color, x, y, z, rot=I: m.add(part, pose=P(x, y, z, rot), color=color)

    # --- base and ground layer ---------------------------------------
    add("3036", "black", -20, 0, -10, RZ)
    add("3710", LBG, -40, -8, -20)                 # gray strip under shop front
    add("3024", LBG, 30, -8, -20)
    add("3710", "red", -20, -8, 60)                # red band under back wall
    add("3710", "red", -70, -8, 30, RZ)            # red band under side walls
    add("3710", "red", 30, -8, 30, RZ)

    # --- patio ---------------------------------------------------------
    add("3666", LBG, -20, -8, -60)
    add("3623", "green", -50, -8, -80)
    add("3024", "green", 30, -8, -80)
    add("6141", "yellow", -50, -8, -40)            # flower pot
    add("64644", "black", -50, -48, -80, RZ2)      # umbrella pole
    add("4740", "red", -50, -56, -80, RZ2)         # umbrella
    add("64644", "black", -70, -40, -40)           # awning posts
    add("64644", "black", -10, -40, -40)

    # --- ground floor walls --------------------------------------------
    add("98283", NOUGAT, -60, -32, 60, R180)
    add("98283", NOUGAT, 20, -32, 60, R180)
    add("3023b", "red", -20, -32, 60, R180)        # back window header
    add("32000", "dark bluish grey", -70, -32, 30, RZ2)
    add("98283", NOUGAT, -70, -32, -10, RZ)
    add("32000", "dark bluish grey", 30, -32, 30, RZ2)
    add("98283", NOUGAT, 30, -32, -10, RZ2)
    add("3005", "trans clear", -50, -32, -20)      # shop windows
    add("3005", "trans clear", -30, -32, -20)
    add("3005", "trans clear", -10, -32, -20)      # door at x=10 left open

    # --- first floor band ------------------------------------------------
    add("3795", LBG, -20, -40, 50)
    add("3795", LBG, -20, -40, 10)
    add("3710", LBG, -40, -40, -20)
    add("3024", LBG, 30, -40, -20)

    # --- awnings -------------------------------------------------------------
    add("3710", "red", -40, -48, -20)
    for x, c in ((-70, "green"), (-50, "white"), (-30, "red"), (-10, "green")):
        add("11477", c, x, -40, -30)
    add("11477", "white", 20, -40, 0, RZ2)
    add("11477", "white", 20, -40, -20, RZ2)

    # --- upper floor, lower course -----------------------------------------
    add("15533", NOUGAT, -40, -64, 0)
    add("15533", NOUGAT, -20, -64, 60, R180)
    add("98283", NOUGAT, -70, -64, 50, RZ)
    add("98283", NOUGAT, 30, -64, 50, RZ2)
    add("98283", NOUGAT, 20, -64, 20)

    # --- upper floor, upper course + sign ------------------------------------
    add("98283", NOUGAT, -60, -88, 60, R180)
    add("98283", NOUGAT, 20, -88, 60, R180)
    add("98283", NOUGAT, -70, -88, 10, RZ)
    add("98283", NOUGAT, -10, -88, 10, RZ2)
    add("3005", NOUGAT, 30, -88, 20)
    add("3023b", "red", -40, -72, 0)
    add("11211", "red", -40, -96, 0)
    add("4150p02", "yellow", -40, -76, -18, (0, 0, -1, -1, 0, 0, 0, 1, 0))
    add("11477", "white", -60, -88, 0, RZ)
    add("11477", "white", -20, -88, 0, RZ2)

    # --- roof -------------------------------------------------------------
    add("3666", LBG, -20, -96, 60)
    add("3795", LBG, -20, -96, 30)
    add("3070b", "white", -70, -104, 20, RZ2)
    add("3070b", "white", 30, -104, 20, RZ2)
    return m


if __name__ == "__main__":
    from brickagent import check, view
    model = build()
    check(model)
    view(model, "scratch/preview.png")
