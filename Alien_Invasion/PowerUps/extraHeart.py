from PowerUps.powerUp import PowerUp

class ExtraHeart(PowerUp):

    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            "images/extraHeart.bmp", 
            0
        )


    def activate(self):
        self.settings.ship_settings.ship_limit += 1

    def deactivate(self):
        pass 
