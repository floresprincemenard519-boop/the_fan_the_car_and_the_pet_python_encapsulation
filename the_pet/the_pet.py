from what_a_pet_is import Pet

if __name__ == "__main__":
    my_pet = Pet()

    print("welcome to veterinary clinic! Please enter your pet's information below.\n")
    name = input("What is your pet's name? \n").title()
    animal = input("What type of animal is your pet? \n").title()
    while True:
        try:
            age = input("How old is your pet? \n").strip()
            if age == "":
                print("Age cannot be empty. Please enter a valid integer for your pet's age.\n")
            elif int(age) < 0 or int(age) == 0:
                print("Age cannot be negative or zero. Please enter a valid integer for your pet's age.\n")
            else:
                age = int(age)
                break
        except ValueError:
            print("Invalid input. Please enter a valid integer for your pet's age.\n")

    my_pet.set_name(name)
    my_pet.set_animal_type(animal)
    my_pet.set_age(age)

    print(f"Your pet's name is {my_pet.get_name()}, it is a {my_pet.get_animal_type()} and it is {my_pet.get_age()} years old.\n")