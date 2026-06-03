class Fan:
    slow = 1
    medium = 2 
    fast = 3

    def __init__(self, speed, on, radius, color):
        self.__speed = speed
        self.__on = on
        self.__radius = radius
        self.__color = color