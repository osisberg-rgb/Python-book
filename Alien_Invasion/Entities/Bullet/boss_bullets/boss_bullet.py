import pygame
from Entities.Bullet.bullet import Bullet

class Boss_Bullet(Bullet):

    def __init__(self, ai_game, boss, image, size, rotation, velocity_x, velocity_y):
        super().__init__(
            ai_game, 
            image,
            size, 
            rotation)
        
        self.boss = boss
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        
        self.rect.midtop = boss.rect.midbottom

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)


    def update(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        self.rect.x = self.x
        self.rect.y = self.y

    def is_off_screen(self):
        return not self.screen_rect.colliderect(self.rect)