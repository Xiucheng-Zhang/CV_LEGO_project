"""Town house, rebuilt with about half the pieces.

Coordinates follow the original model's frame (LDU, -Y up). Wall courses sit at
y = 0, -24, ..., the first floor plates at y = -128, the upper storey from y = -152.
Footprints are given as x/z edges; stud columns are at x = -313 + 20k, z = -152 + 20k.
"""

from brickagent import Assembly, Pose

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
R = (0, 0, -1, 0, 1, 0, 1, 0, 0)  # local x -> +z
RN = (0, 0, 1, 0, 1, 0, -1, 0, 0)  # local x -> -z
F = (-1, 0, 0, 0, 1, 0, 0, 0, -1)


def put(model, stem, color, x, y, z, rot=I):
    return model.add(stem, pose=Pose(rot, (x, y, z)), color=color)


def box(model, stem, color, y, x0, x1, z0, z1):
    """A rectangular brick or plate covering the footprint [x0,x1] x [z0,z1] with its top at y."""
    rot = R if (z1 - z0) > (x1 - x0) else I
    return put(model, stem, color, (x0 + x1) / 2, y, (z0 + z1) / 2, rot)


def build():
    m = Assembly("town_house")
    B = lambda *a: box(m, *a)  # noqa: E731

    put(m, "3857", "green", -3, 24, -2)

    # ---------------- ground floor of the main house ----------------
    put(m, "4347c01", "yellow", -63, -96, 8)
    put(m, "4347c01", "yellow", 17, -96, 8)
    put(m, "3298", "red", -103, -120, 8)  # awning over the windows
    put(m, "3297", "red", -43, -120, 8)
    put(m, "3297", "red", 37, -120, 8)

    # right wall (x 77..97) with its front corner (x 57..77)
    B("3009", "black", 0, 77, 97, 18, 138)
    B("3004", "black", 0, 57, 97, -2, 18)
    for y in (-24, -72, -96, -120):
        B("3008", "blue", y, 77, 97, -2, 158)
    B("3004", "blue", -48, 57, 97, -2, 18)
    B("3009", "blue", -48, 77, 97, 18, 138)
    B("3005", "blue", -48, 77, 97, 138, 158)

    # left wall (x -143..-123), front part only; the annex hides the rest
    B("3004", "black", 0, -143, -103, -2, 18)
    B("3004", "black", 0, -143, -123, 18, 58)
    for y in (-24, -72, -120):
        B("3622", "blue", y, -143, -123, -2, 58)
    for y in (-48, -96):
        B("3004", "blue", y, -143, -103, -2, 18)
        B("3004", "blue", y, -143, -123, 18, 58)

    # ---------------- annex ----------------
    put(m, "3861c", "yellow", -133, -96, 68, R)  # door, next to the main house
    B("3622", "black", 0, -323, -263, 58, 78)
    B("3622", "black", 0, -263, -203, 58, 78)
    B("3010", "black", 0, -323, -303, 78, 158)
    for y in (-24, -48, -72, -96):
        B("3009", "blue", y, -323, -203, 58, 78)
    for y in (-24, -48, -72, -96):
        B("3010", "blue", y, -323, -303, 78, 158)
    B("3622", "blue", -120, -323, -303, 58, 118)
    B("3622", "blue", -120, -303, -243, 58, 78)
    B("3622", "blue", -120, -243, -183, 58, 78)
    B("3622", "blue", -120, -183, -123, 58, 78)
    put(m, "3033", "red", -243, -128, 98)  # annex roof

    # ---------------- first floor and upper storey ----------------
    put(m, "3028", "blue", -23, -128, 98)

    put(m, "3297", "red", -123, -152, 28)  # lower eave
    put(m, "3297", "red", -43, -152, 28)
    put(m, "3297", "red", 37, -152, 28)
    put(m, "3298", "red", 97, -152, 28)

    for x in (-63, -23, 17):
        put(m, "3081bc01", "yellow", x, -200, 28)  # dormer windows

    put(m, "3297", "red", -83, -224, 48)  # roof, front to back
    put(m, "3297", "red", -3, -224, 48)
    put(m, "3298", "red", 57, -224, 48)
    put(m, "3298", "red", -103, -248, 88)
    put(m, "3297", "red", -43, -248, 88)
    put(m, "3297", "red", 37, -248, 88)
    put(m, "3297", "red", -83, -272, 128)
    put(m, "3297", "red", -3, -272, 128)
    put(m, "3298", "red", 57, -272, 128)
    put(m, "3299", "red", -123, -296, 138)
    put(m, "3299", "red", -43, -296, 138)
    put(m, "3299", "red", 37, -296, 138)
    put(m, "3300", "red", 97, -296, 138)

    for x0, x1 in ((-143, -123), (77, 97)):  # gable walls
        xc = (x0 + x1) / 2
        B("3009", "blue", -152, x0, x1, 38, 158)
        put(m, "3038", "red", xc, -176, 48)
        B("3622", "blue", -176, x0, x1, 58, 118)
        B("3004", "blue", -176, x0, x1, 118, 158)
        put(m, "3038", "red", xc, -200, 68)
        B("3010", "blue", -200, x0, x1, 78, 158)
        B("3004", "blue", -224, x0, x1, 118, 158)
    put(m, "3660b", "blue", -133, -248, 138, R)
    put(m, "3660b", "blue", 87, -248, 138, RN)
    put(m, "3039", "red", -143, -224, 88)
    put(m, "3039", "red", -143, -248, 108)
    put(m, "3039", "red", -143, -272, 128)

    # chimney on the right gable
    for y in (-104, -128, -152, -176, -200):
        B("3004", "red", y, 97, 117, 78, 118)
    put(m, "3039", "red", 97, -224, 88)
    B("3003", "red", -248, 77, 117, 78, 118)
    B("3002", "red", -272, 77, 117, 78, 138)
    B("3003", "red", -296, 77, 117, 78, 118)
    for x, z in ((87, 88), (107, 108)):
        put(m, "3062b", "black", x, -320, z)

    # ---------------- patio ----------------
    for x0 in (77, 137, 197, 257):
        B("3622", "blue", 0, x0, x0 + 60, 138, 158)
    for x0 in (97, 157, 217):
        B("3622", "blue", -24, x0, x0 + 60, 138, 158)
    B("3004", "blue", -24, 277, 317, 138, 158)
    for y in (0, -24):
        B("3622", "blue", y, 297, 317, 78, 138)
    put(m, "3957a", "light grey", 307, -32, 108)
    put(m, "3960p04", "white", 307, -125, 108)
    put(m, "3003", "white", 197, 0, -2)
    put(m, "3031", "white", 197, -8, -2)

    # ---------------- garden ----------------
    put(m, "3022", "black", -263, 16, -122)
    put(m, "4345ap03", "yellow", -263, -32, -122, F)
    put(m, "4346p03", "yellow", -263, -32, -122, F)
    return m


if __name__ == "__main__":
    from brickagent import check, connections, parts

    model = build()
    print(len(parts(model)), "parts;", len(connections(model).components), "components")
    check(model)
