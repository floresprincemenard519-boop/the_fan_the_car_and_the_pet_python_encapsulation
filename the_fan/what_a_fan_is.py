class Fan:
    slow = 1
    medium = 2 
    fast = 3

    def __init__(self, speed = slow, on = False, radius = 5, color = "blue"):
        self.__speed = int(speed)
        self.__on = bool(on)
        self.__radius = float(radius)
        self.__color = str(color)

    def get_speed(self):
        return self.__speed
    def get_on(self):
        return self.__on
    def get_radius(self):
        return self.__radius
    def get_color(self):
        return self.__color
    
    def set_speed(self, speed):
        if speed in (self.slow, self.medium, self.fast):
            self.__speed = int(speed)
        else:
            print("Invalid speed value. Speed not changed. Set value to self.slow, self.medium, or self.fast.")
    def set_on(self, on):
        if on in (True, False):
            self.__on = bool(on)
        else:
            print("Invalid on value. On not changed. Set value to True or False.")
    def set_radius(self, radius):
        self.__radius = float(radius)
    def set_color(self, color):
        self.__color = str(color)