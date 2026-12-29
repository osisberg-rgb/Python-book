from Entities.Bullet.bullet import Bullet

class Player_Bullet(Bullet):

    def __init__(self, ai_game):
        super().__init__(
            ai_game, 
            'Entities/Bullet/bullet_images/bullet.bmp',
            (60, 60),
            90)
        
        self.rect.midbottom = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.bullet_settings.bullet_speed
        self.rect.y = self.y

    def is_off_screen(self):
        return self.rect.bottom <= 0