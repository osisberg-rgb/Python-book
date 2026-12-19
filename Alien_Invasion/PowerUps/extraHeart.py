from PowerUps.powerUp import PowerUp

class ExtraHeart(PowerUp):

    def __init__(self, ai_game):
        super().__init__(
            ai_game,
            "images/extraHeart.bmp", 
            0
        )
        self.stats = ai_game.stats


    def activate(self):
        if self.stats.ship_left == 3:
            pass
        else: 
            self.stats.ship_left += 1
        

    def deactivate(self):
        pass 
