
class Bullet_Settings():

    def __init__(self):
        self.bullet_width = 3
        self.bullet_height = 15
        self.reset()

    def reset(self):
        self.bullet_speed = 10.0
        self.bullets_allowed = 20
        self.bullets_per_shot = 1
