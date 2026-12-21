from brickagent import Assembly, UP, move, spin

# Rotations used by the original model (LDraw matrices), as spins about the vertical.
R0 = spin(UP, 0)
R90 = spin(UP, -90)   # LDraw "0 0 1 / 0 1 0 / -1 0 0"
RM90 = spin(UP, 90)   # LDraw "0 0 -1 / 0 1 0 / 1 0 0"
R180 = spin(UP, 180)


def build():
    m = Assembly("town_hall")
    m.contacts = contacts = []

    def put(part, color, x, y, z, rot=R0):
        return m.add(part, pose=move(x, y, z) @ rot, color=color)

    # Base plate.
    put("3036", "black", -10, 0, -20, R90)

    # Plaza: paving, crossing, grass corners and a street lamp.
    put("3666", "light bluish grey", -10, -8, -70)
    put("3023b", "green", -50, -8, -90)
    put("3023b", "green", 30, -8, -90)
    put("64644", "black", -60, -48, -90)

    # Grey ground floor.
    put("3622", "light bluish grey", -40, -24, 50, R180)
    put("3622", "light bluish grey", 20, -24, 50, R180)
    put("32000", "light bluish grey", -60, -24, 20, RM90)
    put("32000", "light bluish grey", 40, -24, 20, RM90)

    # First tan floor: corner piers, back pier (windows are the gaps).
    def floor(y):
        put("3005", "tan", -60, y, 50)
        put("3005", "tan", 40, y, 50)
        put("3004", "tan", -10, y, 50)
        put("2921", "tan", -60, y, 10)
        put("2921", "tan", 40, y, 10)

    def band(y):
        put("3021", "white", -50, y, 30, R90)
        put("3021", "white", 30, y, 30, R90)
        put("3021", "tan", -10, y, 30, R90)

    floor(-48)
    band(-56)
    floor(-80)
    put("3003", "tan", -10, -80, 20)  # tower shaft rising from the second floor
    band(-88)

    # Clock tower.
    put("3003", "tan", -10, -112, 20)
    put("3004", "tan", -10, -136, 30)
    tower = put("11211", "tan", -10, -136, 10)
    clock = m.attach("4150p03", to=tower.open[0], by=("hole", 1), yaw=0, color="white")
    contacts.append((clock.hole[6], tower.open[1]))
    put("30367b", "light bluish grey", -10, -160, 20)

    # Roof slopes on the four corners.
    for x in (-60, 40):
        put("54200", "sand green", x, -88, 10)
        put("54200", "sand green", x, -88, 50, R180)

    # Portico: white colonnade with a sand green pediment.
    put("15332", "white", -10, -48, -30)
    put("54200", "sand green", -20, -48, -30, R90)
    put("54200", "sand green", 0, -48, -30, RM90)
    return m


if __name__ == "__main__":
    from brickagent import check, view

    model = build()
    check(model, contacts=model.contacts)
    view(model, "preview.png")
