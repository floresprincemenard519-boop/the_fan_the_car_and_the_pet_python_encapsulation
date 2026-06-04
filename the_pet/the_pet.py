from what_a_pet_is import Pet

if __name__ == "__main__":
    my_pet = Pet()

    print("welcome to veterinary clinic! Please enter your pet's information below.\n")

    while True:
        name = input("What is your pet's name? \n").title()
        if name == "" or name == " ":
            print("Name cannot be empty. Please enter a valid name for your pet.\n")
        else:
            break

    while True:
        animal_type = input("What type of animal is your pet? \n").title()
        if animal_type == "" or animal_type == " ":
            print("Animal type cannot be empty. Please enter a valid animal type for your pet.\n")
        else:
            break

    while True:
        try:
            age = input("How old is your pet? \n").strip()
            if age == "" or age == " ":
                print("Age cannot be empty. Please enter a valid integer for your pet's age.\n")
            elif int(age) < 0 or int(age) == 0:
                print("Age cannot be negative or zero. Please enter a valid integer for your pet's age.\n")
            else:
                age = int(age)
                break
        except ValueError:
            print("Invalid input. Please enter a valid integer for your pet's age.\n")

    my_pet.set_name(name)
    my_pet.set_animal_type(animal_type)
    my_pet.set_age(age)

    print(f"Your pet's name is {my_pet.get_name()}, it is a {my_pet.get_animal_type()} and it is {my_pet.get_age()} years old.\n")