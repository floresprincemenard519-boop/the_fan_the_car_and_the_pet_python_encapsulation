from what_a_car_is import Car

if __name__ == "__main__":
    honda_nsx = Car(1990, "Honda")

    for acceleration in range(5):
        honda_nsx.accelerate()

    print(f"Current car speed: {honda_nsx.get_speed()} km/h")

    for breaks in range(5):
        honda_nsx.brake()
        print(f"Current car speed: {honda_nsx.get_speed()} km/h")