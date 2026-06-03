from what_a_car_is import Car

if __name__ == "__main__":
    honda_nsx = Car(1990, "Honda")

    honda_nsx.accelerate()
    honda_nsx.accelerate()
    honda_nsx.accelerate()
    honda_nsx.accelerate()
    honda_nsx.accelerate()

    print(f"Current speed: {honda_nsx.get_speed()} km/h")

    honda_nsx.brake()
    honda_nsx.brake()
    honda_nsx.brake()
    honda_nsx.brake()
    honda_nsx.brake()

    print(f"Current speed: {honda_nsx.get_speed()} km/h")