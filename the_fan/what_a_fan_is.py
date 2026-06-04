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
        try:
            return self.__speed
        except AttributeError:
            print("Speed is not set")
            return None
        
    def get_on(self):
        try:
            return self.__on
        except AttributeError:
            print("On status is not set")
            return None

    def get_radius(self):
        try:
            return self.__radius
        except AttributeError:
            print("Radius is not set")
            return None

    def get_color(self):
        try:
            return self.__color
        except AttributeError:
            print("Color is not set")
            return None

    def set_speed(self, speed):
        if speed in (self.slow, self.medium, self.fast):
            self.__speed = int(speed)
        else:
            print("Invalid speed value. Speed set to default. Set value to self.slow, self.medium, or self.fast.")
    
    def set_on(self, on):
        if on in (True, False):
            self.__on = bool(on)
        else:
            print("Invalid on value. On status set to default. Set value to True or False.")

    def set_radius(self, radius):
        try:
            radius = float(radius)
            if radius > 0:
                self.__radius = radius
            else:
                print("Invalid radius value. Radius set to default. Set value to a positive number.")
        except ValueError:
            print("Invalid radius value. Radius set to default. Set value to a number.")
        except Exception as error:
            print(f"An error occurred: {error}. Radius set to default. Set value to a number.")

    def set_color(self, color):
        try:
            self.__color = str(color)
        except ValueError:
            print("Invalid color value. Color set to default. Set value to a string.")
        except Exception as error:
            print(f"An error occurred: {error}. Color set to default. Set value to a string.")