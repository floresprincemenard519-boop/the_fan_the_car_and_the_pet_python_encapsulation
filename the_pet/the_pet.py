from what_a_pet_is import Pet

if __name__ == "__main__":
    my_pet = Pet()
    name = input("What is your pet's name? ")
    animal = input("What type of animal is your pet? ")
    age = input("How old is your pet? ")
    my_pet.set_name(name)
    my_pet.set_animal_type(animal)
    my_pet.set_age(age)
    