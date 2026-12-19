from PowerUps.powerUp import PowerUp

class ExtraBullet(PowerUp):

    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            "images/bullet_powerUp.bmp", 
            5000
        )
        self.bullet_settings = ai_game.settings.bullet_settings


    def activate(self):
        self.bullet_settings.bullets_per_shot = 3
        self.bullet_settings.bullets_allowed = 15


    def deactivate(self):
        self.bullet_settings.bullets_per_shot = 1
        self.bullet_settings.bullets_allowed = 5

