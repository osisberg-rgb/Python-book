import pygame
from pygame.sprite import Sprite
from speedBoost import SpeedBoost

class SpeedBoost(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen

        self.image = pygame.image.load('Alien_Invasion/images/extraHeart.bmp')
        self.image = pygame.transform.scale(self.image, (60,60))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.settings = ai_game.settings

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.start_time = pygame.time.get_ticks()
        self.speed_boost_active = False

        self.speed_boost = SpeedBoost(self)

    def active_powerUp(self, powerUp):
        if powerUp == self.SpeedBoost: 
            self.image = self.speed_boost.image
            self.activate_speed()
            

    def activate_speed(self):
        if self.speed_boost_active:
            self.settings.ship_speed *= 1.5
            if pygame.time.get_ticks() - self.start_time >= 2000:
                self.settings.ship_speed /= 1.5
                self.speed_boost_active = False