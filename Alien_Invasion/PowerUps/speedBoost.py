from PowerUps.powerUp import PowerUp

class SpeedBoost(PowerUp):

    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            "Alien_Invasion/images/speedboost.bmp", 
            5000
        )


    def activate(self):
        self.settings.ship_settings.multiply_speed(1.5)

    def deactivate(self):
        self.settings.ship_settings.multiply_speed(1 / 1.5)
        
