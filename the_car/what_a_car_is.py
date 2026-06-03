class Car:
    def __init__(self, year, make, speed = 0):
        self.__year = int(year)
        self.__make = str(make)
        self.__speed = int(speed)

    def accelerate(self):
        self.__speed += 5
    
    def brake(self):
        self.__speed -= 5
        if self.__speed < 0:
            self.__speed = 0
    
    def get_speed(self):
        return self.__speed