class Pet:
    def __init__(self, name = None, animal_type = None, age = 0):
        self.__name = name
        self.__animal_type = animal_type
        try:
            self.__age = int(age)
        except (ValueError, TypeError):
            print("Age must be a valid integer. Age not set.\n")

    def set_name(self, name):
        self.__name = name

    def set_animal_type(self, animal_type):
        self.__animal_type = animal_type

    def set_age(self, age):
        self.__age = int(age)

    def get_name(self):
        return self.__name
    
    def get_animal_type(self):
        return self.__animal_type

    def get_age(self):
        try:
            return self.__age
        except AttributeError:
            print("Age is not set. Please set a valid age.\n")