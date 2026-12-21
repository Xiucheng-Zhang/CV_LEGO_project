"""A reduced-piece town house, retaining the original roof and garden silhouette."""
from brickagent import Assembly, move, spin, UP


def build():
    model = Assembly("Town house")

    def add(part, color, x, y, z, turn=0):
        return model.add(part, color=color,
                         pose=move(x, y, z) @ spin(UP, turn))

    add("3857", "green", 0, 24, 0)
    # Tall glazed front and two economical continuous side walls.
    for x in (-60, 20):
        add("4347c01", "yellow", x, -96, 10)
    for level in range(5):
        part = "3008" if level in (2, 4) else "3009"
        z = 80 if part == "3008" else 60
        for x in (-110, 70):
            add("3622" if level == 0 and x == -110 else part, "blue", x, -24 * level, 30 if level == 0 and x == -110 else z, 90)
    add("3028", "blue", -20, -128, 100)
    for x in (-80, 40):
        add("3795", "blue", x, -128, 20)

    # The characteristic stepped red roof, dormer, and chimney crown.
    roof = [
        ('3005', 4, 110, -224, 110, 0),
        ('3003', 4, 100, -248, 100, 0),
        ('3002', 4, 100, -272, 110, 90),
        ('3300', 4, 100, -296, 140, 0),
        ('3299', 4, -120, -296, 140, 0),
        ('3298', 4, -100, -120, 10, 0),
        ('3297', 4, -40, -120, 10, 0),
        ('3039', 4, -140, -224, 90, 0),
        ('3038', 4, 90, -176, 50, 0),
        ('3297', 4, 40, -120, 10, 0),
        ('3298', 4, 100, -152, 30, 0),
        ('3297', 4, 40, -152, 30, 0),
        ('3297', 4, -40, -152, 30, 0),
        ('3297', 4, -120, -152, 30, 0),
        ('3038', 4, -130, -176, 50, 0),
        ('3038', 4, -130, -200, 70, 0),
        ('3038', 4, 90, -200, 70, 0),
        ('3005', 4, -110, -224, 70, 0),
        ('3298', 4, 60, -224, 50, 0),
        ('3297', 4, 0, -224, 50, 0),
        ('3005', 4, 70, -224, 70, 0),
        ('3039', 4, 100, -224, 90, 0),
        ('3297', 4, -80, -224, 50, 0),
        ('3039', 4, -140, -248, 110, 0),
        ('3298', 4, -100, -248, 90, 0),
        ('3297', 4, -40, -248, 90, 0),
        ('3297', 4, 40, -248, 90, 0),
        ('3039', 4, -140, -272, 130, 0),
        ('3297', 4, -80, -272, 130, 0),
        ('3297', 4, 0, -272, 130, 0),
        ('3298', 4, 60, -272, 130, 0),
        ('3299', 4, -40, -296, 140, 0),
        ('3299', 4, 40, -296, 140, 0),
        ('3003', 4, 100, -296, 100, 0),
        ('3062b', 0, 110, -320, 110, 0),
        ('3062b', 0, 110, -320, 90, 0),
        ('3062b', 0, 90, -320, 90, 0),
        ('3062b', 0, 90, -320, 110, 0),
    ]
    for part, color, x, y, z, turn in roof:
        add(part, color, x, y, z, turn)
    for x in (-60, -20, 20):
        add("3081bc01", "yellow", x, -200, 30)
    for x in (-90, 50):
        for y in (-176, -200):
            add("3004", "blue", x, y, 40, 90)
    # Open-backed upstairs gables.
    for x in (-130, 90):
        for z in (70, 130):
            add("3622", "blue", x, -152, z, 90)
        add("3010", "blue", x, -176, 120, 90)
        add("3010", "blue", x, -200, 120, 90)
        add("3622", "blue", x, -224, 130, 90)
        add("3004", "blue", x, -248, 140, 90)
    # Red chimney shaft rests on the upper floor.
    for y in (-152, -176, -200):
        add("3004", "red", 110, y, 100, 90)

    # Narrow masonry shaft links the crown to its flared garden-level foot.
    for y in (0, -24):
        add("3045", "red", 110, y, 110)
    for y in (-48, -72):
        add("3622", "red", 110, y, 90, 90)
    for y in (-96, -120):
        add("3004", "red", 110, y, 100, 90)
    add("3023b", "red", 110, -128, 100, 90)

    # Single-storey entrance wing, with a studded red flat roof.
    add("3861c", "yellow", -190, -96, 70, 90)
    for y in (0, -24, -48, -72, -96):
        add("3622", "blue", -290, y, 70)
        add("3004", "blue", -160, y, 70)
    add("3009", "blue", -220, -120, 70)
    add("3033", "red", -240, -128, 100)

    # Low garden boundary and its striped sunshade.
    add("3009", "blue", 140, 0, 150)
    add("3010", "blue", 240, 0, 150)
    add("3004", "blue", 300, 0, 150)
    add("3010", "blue", 310, -24, 120, 90)
    pole = add("3957a", "light grey", 310, -32, 110)
    model.attach("3960p04", to=pole.bar[0], by=("cross", 0),
                 orient=spin(UP, 0), slide=40, color="white")
    # White patio table, chairs, and yellow mailbox.
    add("3003", "white", 200, 0, 0)
    add("3031", "white", 200, -8, 0)
    add("4079", "white", 280, 16, 0, 90)
    add("4079", "white", 200, 16, 80)
    add("3022", "black", -260, 16, -120)
    box = add("4345ap03", "yellow", -260, -32, -120, 180)
    model.attach("4346p03", to=box.hinge[0], by=("hinge", 0),
                 orient=spin(UP, 180), color="yellow")
    return model


if __name__ == "__main__":
    from brickagent import check
    model = build()
    check(model)
    model.write("model.mpd")
