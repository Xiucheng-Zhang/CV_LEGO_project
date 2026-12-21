from brickagent import Assembly, at, check


def build():
    """A low green speedster: 4x6 green floor on four black wheels, a green
    body with a white roof, a yellow nose and a wide rear wing."""
    car = Assembly("speedster")

    floor = car.add("3032", color="green")

    for x in (-50, 50):
        for z in (-30, 30):
            mount = car.attach("2458", to=floor.hole.near((x, 8, z)),
                               by=("stud", 0 if z < 0 else 1),
                               yaw=0 if z < 0 else 180,
                               color="light bluish grey")
            rim = car.attach("55981", to=mount.pin[0], by=("socket", 0),
                             color="light bluish grey")
            car.attach("30648", to=rim.fixed[0], by=("fixed", 0),
                       color="rubber black")

    body = {}
    for x in (-2, 0):
        for z in (-0.5, 0.5):
            body[(x, z)] = car.add("3004", pose=at(x=x, y=-3, z=z), color="green")

    car.add("3022", pose=at(x=-1, y=-4, z=0), color="white")
    car.attach("3460", to=body[(-2, -0.5)].stud[0], by=("hole", 4), yaw=90,
               color="green")
    car.add("3069b", pose=at(x=2, y=-1, z=-0.5), color="yellow")
    car.add("3069b", pose=at(x=2, y=-1, z=0.5), color="yellow")
    return car


if __name__ == "__main__":
    import brickagent
    model = build()
    print("pieces:", len(brickagent.parts(model)))
    check(model)
    model.write("model.mpd")
    brickagent.view(model, "render.png")
