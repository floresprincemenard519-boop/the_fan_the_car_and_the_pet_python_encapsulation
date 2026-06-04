from what_a_fan_is import Fan

if __name__ == "__main__":   
    fan1 = Fan()
    fan2 = Fan()

    fan1.set_speed(fan1.fast)
    fan1.set_on(True)
    fan1.set_radius(10)
    fan1.set_color("yellow")

    fan2.set_speed(fan2.medium)
    fan2.set_on(False)
    fan2.set_radius(5)
    fan2.set_color("blue")

    print(f"Fan 1: Speed = {fan1.get_speed()}, On = {fan1.get_on()}, Radius = {fan1.get_radius()}, Color = {fan1.get_color()}")
    print(f"Fan 2: Speed = {fan2.get_speed()}, On = {fan2.get_on()}, Radius = {fan2.get_radius()}, Color = {fan2.get_color()}")