class Fan:
    slow = 1
    medium = 2 
    fast = 3

    def __init__(self, speed, on, radius, color):
        self.__speed = int(speed)
        self.__on = bool(on)
        self.__radius = float(radius)
        self.__color = str(color)
