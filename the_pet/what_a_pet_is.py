class Pet:
    def __init__(self, name = None, animal = None, age = 0):
        self.__name = name
        self.__animal = animal
        try:
            self.__age = int(age)
        except (ValueError, TypeError):
            print("Age must be a valid integer. Age not set.\n")

    def set_name(self, name):
        self.__name = name

    def set_animal_type(self, animal):
        self.__animal = animal

    def set_age(self, age):
        try:
            self.__age = int(age)
        except (ValueError, TypeError):
            print("Age must be a valid integer. Age not set.\n")

    def get_name(self):
        return self.__name
    
    def get_animal_type(self):
        return self.__animal    
    
    def get_age(self):
        try:
            return self.__age
        except AttributeError:
            print("Age is not set. Please set a valid age.\n")