import pygame
from Entities.Bullet.bullet import Bullet

class Alien_Bullet(Bullet):

    def __init__(self, ai_game, alien):
        super().__init__(
            ai_game, 
            'Entities/Bullet/bullet_images/alien_bullet.bmp',
            (60,60), 
            90)
        
        self.image = pygame.transform.rotate(self.image, 180)
        
        self.rect.midtop = alien.rect.midbottom

        self.y = float(self.rect.y)

    def update(self):
        self.y += self.bullet_settings.bullet_speed
        self.rect.y = self.y

    def is_off_screen(self):
        return self.rect.top >= self.screen_rect.bottom