
class Ship_Settings():

    def __init__(self):
        self.reset()

    def reset(self):
        self.ship_limit = 3
        self.ship_speed = 10.5

    def get_ship_speed(self):
        return self.ship_speed

    def multiply_speed(self, multiplier: float):
        self.ship_speed *= multiplier