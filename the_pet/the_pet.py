from what_a_pet_is import Pet

if __name__ == "__main__":
    name = input("What is your pet's name? ")
    animal = input("What type of animal is your pet? ")
    age = input("How old is your pet? ")
    my_pet = Pet(name, animal, age)
    print(f"Your pet's name is {my_pet.get_name()}, it is a {my_pet.get_animal_type()} and it is {my_pet.get_age()} years old.")